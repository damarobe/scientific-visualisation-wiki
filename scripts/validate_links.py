"""Check static HTML URLs and fragments under a project-site base."""
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlsplit,unquote
from collections import defaultdict
root=Path('site').resolve()
class Links(HTMLParser):
    def __init__(self):
        super().__init__();self.ids=set();self.urls=[]
    def handle_starttag(self,tag,attrs):
        a=dict(attrs)
        if 'id' in a:self.ids.add(a['id'])
        for key in ('href','src'):
            if key in a:self.urls.append(a[key])
pages={}
for f in root.rglob('*.html'):
    parser=Links();parser.feed(f.read_text(encoding='utf-8'));pages[f]=parser
errors=[]
for f,p in pages.items():
    if f.name=='404.html':continue
    for url in p.urls:
        u=urlsplit(url)
        if u.scheme or u.netloc:continue
        target=(f.parent/unquote(u.path)).resolve() if u.path else f
        if target.is_dir():target=target/'index.html'
        if not target.is_file() or (u.fragment and target in pages and unquote(u.fragment) not in pages[target].ids):errors.append((str(f.relative_to(root)),url))
if errors:raise SystemExit(str(errors))
print(f'Validated local links, image paths and fragments in {len(pages)-1} content pages.')
import json
graph=json.loads(Path('docs/assets/graph.js').read_text(encoding='utf-8').removeprefix('const graph=').rstrip(';'))
ids={n['id'] for n in graph['nodes']}
assert len(ids)==len(graph['nodes'])
for a,b,_ in graph['edges']:assert a in ids and b in ids
for n in graph['nodes']:
    u=urlsplit(n['url']);target=(root/'concepts'/u.path).resolve()
    assert target in pages and (not u.fragment or u.fragment in pages[target].ids),n
for inventory in Path('docs/slides').glob('*/inventory.json'):
    data=json.loads(inventory.read_text(encoding='utf-8'));lecture=inventory.parent.name
    for p in data['pages']:
        assert (root/'slides'/lecture/p['image']).is_file()
        assert 'slide-'+str(p['n']) in pages[root/'slides'/lecture/'index.html'].ids
print(f'Validated {len(ids)} graph nodes, {len(graph["edges"])} typed links and all slide references.')
