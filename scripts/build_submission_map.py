"""Build the static overview from the site's Natural Earth geometry and public CSV."""
import math
import re
import xml.etree.ElementTree as ET
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def point(lon, lat):
    # A compact equal-spaced longitude grid, with latitude scaled to fit the masthead.
    return 360 + 1.94 * lon, 13 + (84 - lat) * 2.33


def mercator(lat):
    return math.degrees(math.asinh(math.tan(math.radians(lat))))


def unproject(x, y):
    # Undo the archived worldwide viewport in scripts/build-outreach-map.py.
    scale = 456 / (mercator(84) - mercator(-58))
    lon = (x - 432) / scale
    lat = math.degrees(math.atan(math.sinh(math.radians(mercator(84) - (y - 12) / scale))))
    return point(lon, lat)


def dot_map(groups):
    svg = ET.parse(ROOT / 'assets/maps/outreach-world-20261026.svg')
    grid = {}
    small = {}
    for shape in svg.iter('{http://www.w3.org/2000/svg}path'):
        code = shape.get('data-country')
        if not code:
            continue
        # Even-odd fill of each feature. Only geometry and codes carry over.
        spans = defaultdict(list)
        for ring in shape.get('d').split('Z'):
            points = [unproject(float(x), float(y)) for x, y in re.findall(r'[ML]([0-9.-]+),([0-9.-]+)', ring)]
            if not points:
                continue
            small.setdefault(code, points[0])
            for (x0, y0), (x1, y1) in zip(points, points[1:] + points[:1]):
                for j in range(math.ceil(min(y0, y1) / 5), math.ceil(max(y0, y1) / 5)):
                    spans[j].append(x0 + (5 * j - y0) * (x1 - x0) / (y1 - y0))
        for j, xs in spans.items():
            xs.sort()
            for left, right in zip(xs[::2], xs[1::2]):
                for i in range(math.ceil(left / 5), math.ceil(right / 5)):
                    grid[i, j] = code

    small['GI'] = point(-5.35, 36.14)
    dots = defaultdict(list)
    for (i, j), code in grid.items():
        dots[groups.get(code, 'other')].append((i*5, j*5))
    # Use one marker for destinations below the resolution of the dot grid.
    for code in sorted(groups.keys() - set(grid.values())):
        dots[groups[code]].append(tuple(round(v) for v in small[code]))
    palette = {'other': '#cddbe1', 'vap': '#0a8c82', 'both': '#345897', 'vcp': '#cf7214'}
    lines = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 720 360" width="720" height="360">',
             '<title>VSO · VAP and VCP outreach, October and December 2026</title>']
    for group, color in palette.items():
        width = '5.8' if group == 'vcp' else '3.7'
        d = ''.join(f'M{x} {y}h.01' for x,y in sorted(dots[group]))
        lines.append(f'<path stroke="{color}" stroke-width="{width}" stroke-linecap="round" d="{d}"/>')
    return '\n'.join(lines + ['</svg>', ''])
