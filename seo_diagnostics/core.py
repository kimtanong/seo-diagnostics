import argparse
import json
from pathlib import Path
from urllib.parse import urlsplit
import xml.etree.ElementTree as ET

NS='{http://www.sitemaps.org/schemas/sitemap/0.9}'
LIMIT=5*1024*1024

def origin(url):
    try:
        p=urlsplit(url)
        if p.scheme not in ('http','https') or not p.hostname or p.username is not None or p.password is not None or any(c.isspace() for c in url):
            return None
        return (p.scheme,p.hostname.lower(),p.port if p.port is not None else (443 if p.scheme=='https' else 80))
    except ValueError:
        return None

def check(xml,robots,site,sitemap_url):
    expected=origin(site)
    if expected is None or origin(sitemap_url)!=expected:
        raise ValueError('Expected HTTP(S) origin and same-origin sitemap URL')
    if len(xml)>LIMIT: raise ValueError('Input too large')
    raw=xml.decode('utf-8-sig')
    if '\x00' in raw or '<!DOCTYPE' in raw.upper() or '<!ENTITY' in raw.upper():
        raise ValueError('DTD and entities prohibited')
    root=ET.fromstring(raw)
    if root.tag!=NS+'urlset': raise ValueError('Expected standard sitemap urlset')
    issues=[]; seen=set(); entries=root.findall(NS+'url')
    if not entries: issues.append('No URL entries')
    for i,entry in enumerate(entries,1):
        loc=entry.findall(NS+'loc')
        if len(loc)!=1 or not (loc[0].text or '').strip():
            issues.append(f'Entry {i}: expected one nonempty loc'); continue
        url=loc[0].text.strip()
        if origin(url)!=expected or '#' in url:
            issues.append(f'Entry {i}: invalid or different-origin URL')
        if url in seen: issues.append(f'Entry {i}: duplicate URL')
        seen.add(url)
    declared=[]
    for line in robots.splitlines():
        k,sep,v=line.split('#',1)[0].partition(':')
        if sep and k.strip().lower()=='sitemap': declared.append(v.strip())
    if sitemap_url not in declared: issues.append('Missing sitemap declaration in robots.txt')
    return {'entries':len(entries),'unique_locations':len(seen),'issues':issues}

def read(path):
    with path.open('rb') as f: data=f.read(LIMIT+1)
    if len(data)>LIMIT: raise ValueError('Input too large')
    return data

def main():
    p=argparse.ArgumentParser(description='Offline sitemap diagnostics')
    p.add_argument('origin'); p.add_argument('sitemap_url')
    p.add_argument('xml',type=Path); p.add_argument('robots',type=Path)
    a=p.parse_args()
    try: result=check(read(a.xml),read(a.robots).decode('utf-8-sig'),a.origin,a.sitemap_url)
    except (ValueError,OSError,ET.ParseError) as e: p.exit(2,str(e)+'\n')
    print(json.dumps(result,indent=2)); return int(bool(result['issues']))
if __name__=='__main__': raise SystemExit(main())
