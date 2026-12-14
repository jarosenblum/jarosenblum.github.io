#!/usr/bin/env python3
"""Check rendered local links, fragments, images, canonical URLs, and headings."""
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlsplit, unquote
import sys
root=Path(sys.argv[1] if len(sys.argv)>1 else '_site').resolve()
class Page(HTMLParser):
 def __init__(self,text):
  super().__init__();self.ids=[];self.links=[];self.h1=0;self.canonical=0;self.errors=[];self.feed(text)
 def handle_starttag(self,tag,attrs):
  a=dict(attrs)
  if 'id' in a:self.ids.append(a['id'])
  if tag=='h1':self.h1+=1
  if tag=='link' and a.get('rel')=='canonical':self.canonical+=1
  if tag=='img' and 'alt' not in a:self.errors.append('Image missing alt attribute')
  for key in ['href','src']:
   if key in a:self.links.append(a[key])
pages={f:Page(f.read_text()) for f in root.rglob('*.html') if 'exhibits' not in f.parts}
errors=[];checked=0
# Optional manifest for unchanged large assets omitted only from a local preview.
manifest=set(Path(sys.argv[2]).read_text().splitlines()) if len(sys.argv)>2 else set()
for f,p in pages.items():
 rel=f.relative_to(root)
 if p.h1!=1:errors.append(f'{rel}: expected one h1, got {p.h1}')
 if p.canonical!=1:errors.append(f'{rel}: expected one canonical')
 if len(set(p.ids))!=len(p.ids):errors.append(f'{rel}: duplicate IDs')
 errors.extend(f'{rel}: {e}' for e in p.errors)
 for link in p.links:
  u=urlsplit(link)
  if u.scheme or u.netloc:continue
  target=(root/unquote(u.path.lstrip('/'))) if u.path.startswith('/') else (f.parent/unquote(u.path))
  if not u.path:target=f
  if target.is_dir():target=target/'index.html'
  if not target.exists():
   if str(target.relative_to(root)) not in manifest:errors.append(f'{rel}: missing {link}')
   continue
  checked+=1
  if u.fragment and target in pages and unquote(u.fragment) not in pages[target].ids:errors.append(f'{rel}: missing fragment {link}')
print(f'Checked {len(pages)} pages and {checked} local references.')
for e in errors:print(e)
sys.exit(bool(errors))
