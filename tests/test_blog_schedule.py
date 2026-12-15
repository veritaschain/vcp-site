"""Safety regressions for scheduled release boundaries, not content snapshots."""
import copy
import contextlib
from datetime import timedelta
import importlib.util
import json
from pathlib import Path
import tempfile
import sys
import unittest
from unittest.mock import patch

REPO = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO / 'scripts'))
import blog_schedule as blog


class ScheduledBlogTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.base = Path(self.temp.name)
        self.root = self.base / 'site'; self.root.mkdir()
        self.when = blog.aware('2026-12-05T08:00:00+09:00')
        self.write('_config.yml', 'exclude:\n  - maintenance/\n')
        self.write('blog/ja/index.html', '<html><head></head><body><div class="blog-grid">OLD RECORD</div></body></html>')
        self.write('sitemap.xml', '<?xml version="1.0"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9"><url><loc>https://veritaschain.org/blog/ja/</loc><lastmod>2025-12-01</lastmod></url></urlset>')
        self.write('guides/ja/index.html', 'existing guide')
        self.write('sitemap/index.html', 'existing directory')
        self.write('tools/site-security/policies.json', '{}')
        for index in range(1, 3):
            ident = f'post-{index:03}'
            article = {
                'id': ident, 'title': f'独立した記事 {index}', 'slug': f'synthetic-post-{index}',
                'description': f'合成データの記事説明 {index}', 'cluster': '証拠の確認',
                'intent': f'具体的な問い {index}', 'body_html': '<h2>確認すること</h2><p>' + ('これは原資料に基づく説明です。' * 20) + f'{index}</p>',
                'sources': [{'title': 'GitHub公式資料', 'url': 'https://docs.github.com/en/pages'}],
                'related': [{'label': '実務ガイド', 'url': '/guides/ja/'}],
                'cover_alt': f'証拠確認の流れ {index}', 'cover_file': 'cover.svg', 'reviewed_at': '2026-12-04',
            }
            self.write(str(blog.QUEUE / 'articles' / ident / 'article.json'), blog.json_bytes(article))
            self.write(str(blog.QUEUE / 'articles' / ident / 'cover.svg'), '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 630"><rect width="1200" height="630" fill="#123456"/></svg>')
        blog.seal(self.root, self.when, count=2)
        self.items = blog.load_queue(self.root, count=2)

    def tearDown(self):
        self.temp.cleanup()

    def write(self, relative, data):
        path = self.root / relative; path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(data.encode() if isinstance(data, str) else data)
        return path

    def change_manifest(self, edit):
        path = self.root / blog.QUEUE / 'manifest.json'
        data = blog.read_json(path); edit(data); path.write_bytes(blog.json_bytes(data))

    def stage_checks(self, stage):
        # Fixture-only replacement: production always invokes unchanged project checks.
        page = blog.target_paths(self.items[0])[0]
        (stage / 'sitemap/index.html').write_text('/' + page.removesuffix('index.html'))

    def prepare(self, when=None, check=None):
        now = when or self.when
        with patch.object(blog, 'real_now', return_value=now):
            return blog.prepare(self.root, self.items, now, self.base / 'backup', check or self.stage_checks)

    @contextlib.contextmanager
    def partial_write_error(self, parent):
        original_create = blog.tempfile.mkstemp
        original_write = blog.os.write
        selected = set(); failed = []
        def create(*args, **kwargs):
            fd, name = original_create(*args, **kwargs)
            if Path(name).parent == parent:
                selected.add(fd)
            return fd, name
        def write(fd, data):
            if fd in selected and not failed:
                original_write(fd, data[:17])
                failed.append(True)
                raise OSError('synthetic partial write after 17 bytes')
            return original_write(fd, data)
        with patch.object(blog.tempfile, 'mkstemp', create), patch.object(blog.os, 'write', write):
            yield failed

    def public_fixture_fetch(self, url):
        target = self.root / url.removeprefix(blog.ORIGIN + '/')
        if target.is_dir():
            target /= 'index.html'
        return target.read_bytes()

    def test_boundary_and_utc_equivalence(self):
        empty = blog.read_state(self.root)
        for value in ('2026-12-05T07:59:59+09:00', '2026-12-04T22:59:59Z'):
            item, _ = blog.select_due(self.items, empty, blog.aware(value), self.root)
            self.assertIsNone(item)
        for value in ('2026-12-05T08:00:00+09:00', '2026-12-04T23:00:00Z'):
            item, reason = blog.select_due(self.items, empty, blog.aware(value), self.root)
            self.assertEqual((item['row']['id'], reason), ('post-001', 'due'))

    def test_naive_time_rejected(self):
        with self.assertRaisesRegex(ValueError, 'offset'):
            blog.aware('2026-12-05T08:00:00')

    def test_missed_day_before_eight_remains_unpublished(self):
        item, reason = blog.select_due(self.items, blog.read_state(self.root), blog.aware('2026-12-06T07:59:59+09:00'), self.root)
        self.assertIsNone(item)
        self.assertEqual(reason, 'before_daily_release_time')

    def test_future_clock_override_cannot_publish(self):
        with patch.object(blog, 'real_now', return_value=self.when - timedelta(days=1)):
            with self.assertRaisesRegex(ValueError, 'Future --now'):
                blog.prepare(self.root, self.items, self.when, self.base / 'backup', self.stage_checks)
        self.assertFalse((self.root / blog.target_paths(self.items[0])[0]).exists())

    def test_backdated_clock_cannot_prepare_or_bypass_daily_limit(self):
        before = blog.inventory(self.root)
        with patch.object(blog, 'real_now', return_value=self.when + timedelta(days=2)):
            for claimed in (self.when, self.when + timedelta(days=1)):
                with self.assertRaisesRegex(ValueError, 'stale/backdated'):
                    blog.prepare(self.root, self.items, claimed, self.base / 'backup', self.stage_checks)
        self.assertEqual(before, blog.inventory(self.root))
        self.assertFalse((self.base / 'backup').exists())

    def test_clock_tolerance_never_advances_deadline(self):
        with patch.object(blog, 'real_now', return_value=self.when - timedelta(seconds=1)):
            result = blog.prepare(self.root, self.items, self.when, self.base / 'backup', self.stage_checks)
        self.assertFalse(result['prepared'])
        self.assertFalse((self.root / blog.target_paths(self.items[0])[0]).exists())

    def test_release_records_actual_time_within_clock_tolerance(self):
        actual = self.when + timedelta(seconds=3)
        with patch.object(blog, 'real_now', return_value=actual):
            blog.prepare(self.root, self.items, self.when, self.base / 'backup', self.stage_checks)
        self.assertEqual(blog.read_state(self.root)['records'][0]['release_started_at'], actual.isoformat())

    def test_publishes_only_one_and_updates_only_the_changed_listing_and_post_dates(self):
        path = self.root / 'sitemap.xml'
        other = '<url><loc>https://veritaschain.org/blog/</loc><lastmod>2025-12-01</lastmod></url>'
        path.write_text(path.read_text().replace('</urlset>', other + '</urlset>'))
        result = self.prepare(self.when + timedelta(days=2))
        self.assertEqual(result['id'], 'post-001')
        self.assertFalse((self.root / blog.target_paths(self.items[1])[0]).exists())
        self.assertIn('OLD RECORD', (self.root / 'blog/ja/index.html').read_text())
        sitemap = path.read_text()
        self.assertIn(other, sitemap)
        self.assertIn('<loc>https://veritaschain.org/blog/ja/</loc><lastmod>2026-12-07</lastmod>', sitemap)
        self.assertEqual(sitemap.count('<lastmod>2026-12-07</lastmod>'), 2)
        state = blog.read_state(self.root)['records'][0]
        self.assertEqual(state['scheduled_at'], self.when.isoformat())
        self.assertEqual(state['release_started_at'], (self.when + timedelta(days=2)).isoformat())
        self.assertIsNone(state['public_verified_at'])

    def test_sitemap_requires_an_unambiguous_japanese_listing_date(self):
        source = (self.root / 'sitemap.xml').read_text()
        for invalid in (source.replace('/blog/ja/', '/blog/zh/'),
                        source.replace('<lastmod>2025-12-01</lastmod>', ''),
                        source.replace('<url>', '<url><loc>https://veritaschain.org/blog/ja/</loc></url><url>')):
            with self.subTest(sitemap=invalid), self.assertRaisesRegex(ValueError, 'Japanese blog listing'):
                blog.add_sitemap(invalid, self.items[0], self.when)

    def test_rerun_waits_for_public_verification(self):
        self.prepare()
        before = blog.inventory(self.root)
        again = self.prepare(self.when + timedelta(days=1))
        self.assertEqual(again, {'prepared': False, 'reason': 'awaiting_public_verification'})
        self.assertEqual(before, blog.inventory(self.root))

    def test_same_day_verified_release_blocks_another(self):
        self.prepare(self.when + timedelta(days=1))
        state = blog.read_state(self.root)
        state['records'][0]['public_verified_at'] = (self.when + timedelta(days=1, minutes=5)).isoformat()
        item, reason = blog.select_due(self.items, state, self.when + timedelta(days=1, hours=1), self.root)
        self.assertIsNone(item)
        self.assertEqual(reason, 'daily_limit_reached')

    def test_verification_on_next_day_also_counts_for_daily_limit(self):
        self.prepare()
        state = blog.read_state(self.root)
        state['records'][0]['public_verified_at'] = (self.when + timedelta(days=1)).isoformat()
        self.assertEqual(blog.select_due(self.items, state, self.when + timedelta(days=1, minutes=2), self.root)[1], 'daily_limit_reached')

    def test_failed_check_makes_no_public_changes(self):
        before = blog.inventory(self.root)
        def fail(stage):
            raise ValueError('synthetic failed check')
        with self.assertRaisesRegex(ValueError, 'synthetic failed'):
            self.prepare(check=fail)
        self.assertEqual(before, blog.inventory(self.root))
        self.assertFalse((self.base / 'backup').exists())

    def test_unexpected_generator_change_cannot_escape_allowlist(self):
        before = blog.inventory(self.root)
        def unrelated(stage):
            (stage / 'guides/ja/index.html').write_text('tampered old guide')
        with self.assertRaisesRegex(ValueError, 'unexpected file'):
            self.prepare(check=unrelated)
        self.assertEqual(before, blog.inventory(self.root))

    def test_concurrent_change_stops_before_copying(self):
        def concurrent(stage):
            (self.root / 'guides/ja/index.html').write_text('concurrent legitimate change')
        with self.assertRaisesRegex(ValueError, 'concurrently'):
            self.prepare(check=concurrent)
        self.assertFalse((self.root / blog.target_paths(self.items[0])[0]).exists())

    def test_backup_is_required_outside_repo_and_not_overwritten(self):
        with patch.object(blog, 'real_now', return_value=self.when):
            with self.assertRaisesRegex(ValueError, 'outside'):
                blog.prepare(self.root, self.items, self.when, self.root / 'backup', self.stage_checks)
            (self.base / 'backup').mkdir()
            with self.assertRaisesRegex(ValueError, 'new'):
                blog.prepare(self.root, self.items, self.when, self.base / 'backup', self.stage_checks)

    def test_backup_has_original_bytes_and_hashes(self):
        original = (self.root / 'blog/ja/index.html').read_bytes()
        self.prepare()
        self.assertEqual((self.base / 'backup/before/blog/ja/index.html').read_bytes(), original)
        record = blog.read_json(self.base / 'backup/preparation.json')
        row = next(r for r in record['files'] if r['path'] == 'blog/ja/index.html')
        self.assertEqual(row['before_sha256'], blog.sha(original))
        self.assertEqual(record['status'], 'prepared_not_deployed')

    def test_partial_write_preserves_existing_index_and_rolls_back_prior_files(self):
        before = blog.inventory(self.root)
        original = (self.root / 'blog/ja/index.html').read_bytes()
        with self.partial_write_error(self.root / 'blog/ja') as failed:
            with self.assertRaisesRegex(OSError, 'partial write'):
                self.prepare()
        self.assertTrue(failed)
        self.assertEqual(before, blog.inventory(self.root))
        self.assertEqual((self.base / 'backup/before/blog/ja/index.html').read_bytes(), original)
        self.assertFalse(list(self.root.rglob('.blog-schedule-*.tmp')))

    def test_partial_new_article_write_leaves_no_discoverable_file(self):
        before = blog.inventory(self.root)
        page = self.root / blog.target_paths(self.items[0])[0]
        with self.partial_write_error(page.parent) as failed:
            with self.assertRaisesRegex(OSError, 'partial write'):
                self.prepare()
        self.assertTrue(failed)
        self.assertFalse(page.exists())
        self.assertEqual(before, blog.inventory(self.root))
        self.assertFalse(list(self.root.rglob('.blog-schedule-*.tmp')))

    def test_rollback_failure_reports_backup_and_restores_other_targets(self):
        before = blog.inventory(self.root)
        original = blog.atomic_write
        failed = []
        def fail(path, data):
            if path == self.root / 'sitemap/index.html' and not failed:
                failed.append(True)
                raise OSError('synthetic apply failure')
            if failed and path == self.root / 'blog/ja/index.html':
                raise OSError('synthetic rollback failure')
            return original(path, data)
        with patch.object(blog, 'atomic_write', fail):
            with self.assertRaisesRegex(OSError, 'rollback incomplete') as caught:
                self.prepare()
        self.assertIn(str(self.base / 'backup'), str(caught.exception))
        self.assertIn('blog/ja/index.html', str(caught.exception))
        after = blog.inventory(self.root)
        changed = {p for p in before.keys() | after.keys() if before.get(p) != after.get(p)}
        self.assertEqual(changed, {'blog/ja/index.html'})
        self.assertEqual(blog.sha((self.base / 'backup/before/blog/ja/index.html').read_bytes()), before['blog/ja/index.html'])

    def test_atomic_write_handles_short_writes_and_preserves_permissions(self):
        target = self.base / 'atomic.txt'; target.write_bytes(b'old'); target.chmod(0o640)
        original = blog.os.write
        with patch.object(blog.os, 'write', lambda fd, data: original(fd, data[:3])):
            blog.atomic_write(target, b'complete replacement bytes')
        self.assertEqual(target.read_bytes(), b'complete replacement bytes')
        self.assertEqual(target.stat().st_mode & 0o777, 0o640)
        self.assertFalse(list(self.base.glob('.blog-schedule-*.tmp')))

    def test_atomic_sync_or_replace_failure_preserves_original(self):
        target = self.base / 'atomic.txt'; target.write_bytes(b'original bytes')
        for operation in ('fsync', 'replace'):
            with self.subTest(operation=operation):
                with patch.object(blog.os, operation, side_effect=OSError('synthetic I/O failure')):
                    with self.assertRaisesRegex(OSError, 'I/O failure'):
                        blog.atomic_write(target, b'new bytes')
                self.assertEqual(target.read_bytes(), b'original bytes')
                self.assertFalse(list(self.base.glob('.blog-schedule-*.tmp')))

    def test_source_and_cover_hash_changes_block(self):
        for kind in ('article', 'cover'):
            with self.subTest(kind=kind):
                path = (self.root / blog.QUEUE / 'articles/post-001/article.json') if kind == 'article' else self.items[0]['cover']
                original = path.read_bytes(); path.write_bytes(original + b' ')
                with self.assertRaisesRegex(ValueError, 'hash mismatch'):
                    blog.load_queue(self.root, count=2)
                path.write_bytes(original)

    def test_duplicate_schedule_is_rejected(self):
        self.change_manifest(lambda m: m['articles'][1].update(scheduled_at=m['articles'][0]['scheduled_at']))
        with self.assertRaisesRegex(ValueError, 'consecutive unique'):
            blog.load_queue(self.root, count=2)

    def test_manifest_path_escape_is_rejected(self):
        self.change_manifest(lambda m: m['articles'][0].update(file='../outside.json'))
        with self.assertRaisesRegex(ValueError, 'Unsafe path'):
            blog.load_queue(self.root, count=2)

    def test_queue_needs_pages_exclusion(self):
        self.write('_config.yml', 'exclude: []')
        with self.assertRaisesRegex(ValueError, 'exclusion'):
            blog.load_queue(self.root, count=2)

    def test_unsafe_body_elements_and_links_rejected(self):
        tail = '<p>' + '安全な本文。' * 60 + '</p>'
        for value in ('<script>alert(1)</script>', '<img src="https://example.com/a">', '<p onclick="x()">text</p>', '<a href="javascript:alert(1)">x</a>', '<iframe></iframe>', '<h1>second</h1>'):
            with self.subTest(value=value):
                with self.assertRaises(ValueError):
                    blog.BodyValidator(value + tail)

    def test_mismatched_html_and_duplicate_attribute_rejected(self):
        for value in ('<p><strong>x</p></strong>', '<a href="https://example.com" href="https://example.org">x</a>'):
            with self.assertRaises(ValueError):
                blog.BodyValidator(value)

    def test_active_or_external_svg_rejected(self):
        for inner in ('<script>alert(1)</script>', '<image href="https://example.com/a"/>', '<rect onclick="x()"/>', '<rect fill="url(https://example.com/a)"/>'):
            path = self.base / 'bad.svg'; path.write_text('<svg xmlns="http://www.w3.org/2000/svg">' + inner + '</svg>')
            with self.assertRaises(ValueError):
                blog.validate_cover(path)

    def test_future_links_and_image_references_are_rejected(self):
        for target in blog.target_paths(self.items[1]):
            self.write('future-discovery.json', json.dumps({'url': '/' + target.removesuffix('index.html')}))
            with self.assertRaisesRegex(ValueError, 'Future article'):
                blog.assert_no_future_discovery(self.items, blog.read_state(self.root), self.root)

    def test_unrecorded_future_html_blocks(self):
        self.write(blog.target_paths(self.items[1])[0], 'future leak')
        with self.assertRaisesRegex(ValueError, 'Unrecorded/future'):
            blog.validate_state(self.items, blog.read_state(self.root), self.root)

    def test_existing_published_bytes_cannot_be_rewritten(self):
        self.prepare()
        self.write(blog.target_paths(self.items[0])[0], 'changed old published body')
        with self.assertRaisesRegex(ValueError, 'bytes changed'):
            blog.validate_state(self.items, blog.read_state(self.root), self.root)

    def test_preview_is_outside_site_noindex_and_without_analytics(self):
        with self.assertRaisesRegex(ValueError, 'outside'):
            blog.preview(self.items, self.root / 'preview', self.root)
        out = self.base / 'preview'
        result = blog.preview(self.items, out, self.root)
        self.assertEqual(result['preview_articles'], 2)
        text = (out / blog.target_paths(self.items[1])[0]).read_text()
        self.assertIn('noindex, nofollow', text)
        self.assertNotIn('/assets/js/analytics.js', text)
        self.assertFalse((self.root / blog.target_paths(self.items[1])[0]).exists())

    def test_template_has_status_metadata_and_no_fake_languages(self):
        text = blog.render_article(self.items[0], self.when).decode()
        for required in ('未採択', '独立した第三者による再現は未成立', '自社CI', '固定配布物', 'data-site-csp="1"', 'BlogPosting', '/assets/blog/scheduled/', '/assets/js/analytics.js'):
            self.assertIn(required, text)
        self.assertNotIn('hreflang=', text)
        self.assertEqual(text.count('<h1>'), 1)
        self.assertIn('property="og:image:width" content="1200"', text)
        self.assertIn('property="og:image:height" content="630"', text)
        self.assertIn('name="twitter:image:alt"', text)
        structured = json.loads(text.split('<script type="application/ld+json">')[1].split('</script>')[0])
        self.assertEqual(structured['publisher']['@type'], 'Organization')
        self.assertEqual(structured['publisher']['name'], 'VeritasChain Standards Organization (VSO)')

    def test_public_verification_requires_exact_bytes_and_discovery(self):
        self.prepare()
        state_before = (self.root / blog.QUEUE / 'publication-state.json').read_bytes()
        def fetch(url):
            relative = url.removeprefix(blog.ORIGIN + '/')
            target = self.root / relative
            if target.is_dir():
                target /= 'index.html'
            return target.read_bytes()
        with patch.object(blog, 'real_now', return_value=self.when + timedelta(minutes=10)):
            with self.assertRaisesRegex(ValueError, 'hash mismatch'):
                blog.verify_publication(self.root, self.items, self.when + timedelta(minutes=10), lambda _: b'wrong bytes')
            self.assertEqual((self.root / blog.QUEUE / 'publication-state.json').read_bytes(), state_before)
            result = blog.verify_publication(self.root, self.items, self.when + timedelta(minutes=10), fetch)
            self.assertEqual(result['verified'], 'post-001')
            self.assertIsNotNone(blog.read_state(self.root)['records'][0]['public_verified_at'])

    def test_partial_verification_state_write_preserves_valid_pending_ledger(self):
        self.prepare()
        state = self.root / blog.QUEUE / 'publication-state.json'
        original = state.read_bytes()
        now = self.when + timedelta(minutes=10)
        with patch.object(blog, 'real_now', return_value=now), self.partial_write_error(state.parent) as failed:
            with self.assertRaisesRegex(OSError, 'partial write'):
                blog.verify_publication(self.root, self.items, now, self.public_fixture_fetch)
        self.assertTrue(failed)
        self.assertEqual(state.read_bytes(), original)
        self.assertIsNone(blog.read_state(self.root)['records'][0]['public_verified_at'])
        self.assertFalse(list(state.parent.glob('.blog-schedule-*.tmp')))

    def test_backdated_verification_cannot_backdate_publication_day(self):
        self.prepare()
        state = self.root / blog.QUEUE / 'publication-state.json'
        original = state.read_bytes()
        with patch.object(blog, 'real_now', return_value=self.when + timedelta(days=2)):
            with self.assertRaisesRegex(ValueError, 'stale/backdated'):
                blog.verify_publication(self.root, self.items, self.when + timedelta(minutes=5), self.public_fixture_fetch)
        self.assertEqual(state.read_bytes(), original)

    def test_verification_records_completion_day_after_public_fetches(self):
        self.prepare()
        started = blog.aware('2026-12-05T23:59:59+09:00')
        completed = blog.aware('2026-12-06T00:00:01+09:00')
        with patch.object(blog, 'real_now', side_effect=[started, completed]):
            result = blog.verify_publication(self.root, self.items, started, self.public_fixture_fetch)
        self.assertEqual(result['public_verified_at'], completed.isoformat())
        state = blog.read_state(self.root)
        self.assertEqual(state['records'][0]['public_verified_at'], completed.isoformat())
        self.assertEqual(blog.select_due(self.items, state, self.when + timedelta(days=1), self.root)[1], 'daily_limit_reached')

    def test_no_source_reseal_over_approved_manifest(self):
        with self.assertRaisesRegex(ValueError, 'already sealed'):
            blog.seal(self.root, self.when, count=2)

    def test_duplicate_json_keys_not_silently_accepted(self):
        path = self.base / 'duplicates.json'; path.write_text('{"status": true, "status": false}')
        with self.assertRaisesRegex(ValueError, 'Duplicate JSON'):
            blog.read_json(path)


if __name__ == '__main__':
    unittest.main()
