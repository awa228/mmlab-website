# coding: utf-8
from pathlib import Path
from html.parser import HTMLParser
from urllib.parse import urlsplit, unquote
import json
root=Path(__file__).resolve().parents[1]
class Doc(HTMLParser):
 def __init__(self,s):
  super().__init__();self.refs=[];self.ids=set();self.lang=None;self.feed(s)
 def handle_starttag(self,tag,attrs):
  a=dict(attrs)
  if tag=='html':self.lang=a.get('lang')
  if 'id' in a:self.ids.add(a['id'])
  for key in ('href','src'):
   if key in a:self.refs.append(a[key])
docs={p:Doc(p.read_text(encoding='utf-8')) for p in root.rglob('*.html')}
errors=[];count=0
for p,d in docs.items():
 if d.lang not in ('ja','en'):errors.append(str(p)+': missing language')
 for ref in d.refs:
  u=urlsplit(ref)
  if u.scheme or u.netloc:continue
  target=(p.parent/unquote(u.path)).resolve() if u.path else p
  if target.is_dir():target=target/'index.html'
  count+=1
  if not target.exists():errors.append(f'{p.relative_to(root)} -> {ref}')
  elif u.fragment and target in docs and u.fragment not in docs[target].ids:errors.append(f'Missing anchor: {ref}')
expected=6+4*len(json.loads((root/'site.json').read_text(encoding='utf-8'))['apps'])
assert len(docs)==expected,(len(docs),expected)
assert not errors,'\n'.join(errors)
print(f'PASS: {len(docs)} bilingual pages; {count} local file and anchor references checked.')
