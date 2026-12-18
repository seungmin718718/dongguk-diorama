from base import *
import gzip,pathlib,xml.etree.ElementTree as ET
ways={i for i,t,p in data if i>0 and None not in p and inside(center(list(map(xy,p))))}
a=gzip.open(pathlib.Path.home()/'Downloads/Seoul.osm.gz')
raw=b''
while b'<relation ' not in raw:
 raw=raw[-40:]+a.read(1048576)
 if len(raw)<=40:break
raw=raw[raw.index(b'<relation '):]+a.read()
for rel in raw.split(b'</relation>')[:-1]:
 el=ET.fromstring(rel+b'</relation>')
 tags={j.get('k'):j.get('v') for j in el.findall('tag')}
 ids=[int(j.get('ref')) for j in el.findall('member') if j.get('type')=='way']
 if ways.intersection(ids) and len(ids)<100:print(el.get('id'),tags,ids[:10])
