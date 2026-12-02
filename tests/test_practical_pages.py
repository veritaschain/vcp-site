"""Keep edited practical guides reproducible from their authored source data."""
import importlib.util
from pathlib import Path
import sys
import unittest


ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'scripts'))
SPEC = importlib.util.spec_from_file_location(
    'practical_pages_builder', ROOT / 'scripts/build-practical-pages.py'
)
BUILDER = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(BUILDER)


class PracticalPageGenerationTests(unittest.TestCase):
    def test_committed_pages_match_authored_sources(self):
        documents = BUILDER.load_documents()
        for document in documents:
            for language in BUILDER.LANGUAGES:
                path, rendered = BUILDER.render(document, language, documents)
                with self.subTest(path=path):
                    self.assertEqual((ROOT / path).read_text(encoding='utf-8'), rendered)


if __name__ == '__main__':
    unittest.main()
