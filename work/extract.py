import gzip,pathlib,json,re,html
f=gzip.open(pathlib.Path.home()/'Downloads/Seoul.osm.gz')
nodes={};features=[];valid=False;tags={};refs=[]
for l in f:
 if l.startswith(b'  <node '):
  valid=False
  if b'lat="37.55' not in l and b'lat="37.56' not in l:continue
  _,id,*_,a,sep,b,end=l.split(b'"')
  x=float(b);y=float(a)
  if 126.991<x<127.008 and 37.552<y<37.565:
   nodes[id]=[x,y];valid=True;tags={}
 elif l.startswith(b'  <way '):
  valid=True;id=l.split(b'"')[1];tags={};refs=[]
 elif l.startswith(b'  <relation '):break
 elif valid:
  if l.startswith(b'    <nd '):refs.append(l.split(b'"')[1])
  elif l.startswith(b'    <tag '):
   _,k,_,v,_=l.decode().split('"');tags[k]=html.unescape(v)
  elif l.startswith(b'  </way'):
   if any(n in nodes for n in refs):features.append([int(id),tags,[nodes.get(n) for n in refs]])
  elif l.startswith(b'  </node') and tags:features.append([-int(id),tags,[nodes[id]]])
json.dump(features,open('osm.json','w'))
print(len(nodes),len(features))
