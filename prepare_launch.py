"""Activate indexing only after business/compliance and deployment approval."""
import argparse,re
from pathlib import Path
p=argparse.ArgumentParser(); p.add_argument('--domain',default='https://mendozashimadvisory.com'); p.add_argument('--approve',action='store_true'); a=p.parse_args()
if not a.approve or not re.fullmatch(r'https://[A-Za-z0-9.-]+/?',a.domain): p.error('Supply an approved HTTPS domain and --approve')
root=Path(__file__).parent/'site'; domain=a.domain.rstrip('/')
for f in [*root.glob('*.html'),root/'sitemap.xml']:
 t=f.read_text(); t=t.replace('https://mendozashimadvisory.com',domain)
 if f.name!='404.html': t=t.replace('noindex,follow','index,follow')
 f.write_text(t)
h=root/'_headers'; h.write_text(re.sub(r'^  X-Robots-Tag: noindex.*\n','',h.read_text(),flags=re.M))
(root/'robots.txt').write_text(f'User-agent: *\nAllow: /\nSitemap: {domain}/sitemap.xml\n')
print('Indexing activated locally; verify deployed routing and headers.')
