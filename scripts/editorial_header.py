"""Site navigation for editorial pages that retain a local section and language bar."""

HEADER_VERSION = '20261205c'
HEADER_ASSETS = (
    f'<link id="vcp-header-css" rel="stylesheet" href="/assets/css/vcp-header.css?v={HEADER_VERSION}">\n'
    f'<script defer src="/assets/js/vcp-header.js?v={HEADER_VERSION}"></script>'
)


def editorial_header(lang):
    return (
        f'<vcp-header class="vso-editorial-header" theme="light" design="showcase" '
        f'lang="{lang}" show-lang-switcher="false"></vcp-header>'
    )
