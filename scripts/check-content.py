#!/usr/bin/env python3
"""Offline structural checks plus optional post-Zola-build verification."""
from pathlib import Path
import json, re, sys, tomllib
from urllib.parse import urlsplit
root = Path(__file__).resolve().parent.parent
content = root / 'content'
config = tomllib.loads((root / 'zola.toml').read_text())
assert config['theme'] == 'tanuki' and config['extra']['mode'] == 'docs'
assert config['build_search_index'] is True
pages = sorted(content.rglob('*.md'))
assert pages
errors = []
weights = {}
for page in pages:
    body = page.read_text()
    try:
        assert body.startswith('+++\n'), 'missing front matter'
        _, header, markdown = body.split('+++', 2)
        meta = tomllib.loads(header)
        assert meta.get('title'), 'missing title'
        if page.name == '_index.md':
            assert meta['sort_by'] == 'weight', 'sections must use weight sorting'
        if page != content / '_index.md':
            assert isinstance(meta.get('weight'), int), 'missing integer weight'
            group = (page.parent if page.name != '_index.md' else page.parent.parent, meta['weight'])
            assert group not in weights, f'duplicate weight with {weights.get(group)}'
            weights[group] = page
        assert sum(line.startswith('```') for line in markdown.splitlines()) % 2 == 0, 'unbalanced code fence'
        for link in re.findall(r'\]\(@/([^\s)#]+)', markdown):
            assert (content / link).is_file(), f'broken internal source link: {link}'
        for link in re.findall(r'\]\(\.\./\.\./examples/([^\s)#]+)', markdown):
            assert (root / 'static/examples' / link).is_file(), f'broken sample link: {link}'
    except (AssertionError, ValueError, KeyError) as exc:
        errors.append(f'{page.relative_to(root)}: {exc}')
for f in (root / 'static/examples').glob('*.jsonc'):
    json.loads(f.read_text())
for f in (root / 'static/examples').glob('*.json'):
    json.loads(f.read_text())
if '--built' in sys.argv:
    out = root / 'public'
    for page in pages:
        rel = page.relative_to(content)
        target = out / (rel.parent if rel.name == '_index.md' else rel.with_suffix('')) / 'index.html'
        if not target.is_file() or target.stat().st_size == 0:
            errors.append(f'missing rendered page: {target.relative_to(root)}')
    for sample in (root / 'static/examples').iterdir():
        if not (out / 'examples' / sample.name).is_file():
            errors.append(f'missing rendered example: {sample.name}')
    if not any(out.glob('search_index.*')):
        errors.append('missing search index')
if errors:
    print('\n'.join(errors), file=sys.stderr)
    raise SystemExit(1)
print(f'Checked {len(pages)} Markdown files and sample links' + (' plus generated site' if '--built' in sys.argv else ''))
