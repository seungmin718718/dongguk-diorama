from check import *
features=[];bg=[]
for i,t,p in data:
 if None in p or not t:continue
 q=list(map(xy,p));c=center(q)
 if not any(-470<x<570 and -470<y<410 for x,y in q):continue
 core=inside(c) or i==268230784
 road=t.get('highway')
 if i==268230784:k='camp'
 elif i in [-2772185607,-2771834434]:k='gate'
 elif i<0:
  if core and road=='elevator':k='lift'
  else:continue
 elif 'building' in t and p[0]==p[-1]:k='building'
 elif road in ['footway','pedestrian','steps','path','service','cycleway','unclassified','residential','secondary','tertiary','primary','living_street','trunk','secondary_link','primary_link']:
  k='steps' if road=='steps' else 'walk' if road in ['footway','pedestrian','path','cycleway'] else 'road'
  core=any(inside(a) for a in q)
 elif t.get('leisure')=='pitch':k='pitch'
 elif t.get('landuse') in ('forest','grass') or t.get('natural') in ('wood','grassland','heath') or t.get('leisure')=='park':k='green'
 elif t.get('amenity')=='parking':k='parking'
 else:continue
 if not core:
  if k in ('building','green','road','walk','pitch'):bg.append([k,q])
  continue
 geom='Point' if i<0 else 'Polygon' if p[0]==p[-1] and (not road or t.get('area')=='yes' or k=='building') else 'LineString'
 props={'id':i,'layer':k,**{s:t[s] for s in ['name','height','building:levels','building','highway','bridge','tunnel','layer:level','level','wheelchair','incline','surface','step_count','access','sport'] if s in t}}
 features.append(dict(type='Feature',properties=props,geometry=dict(type=geom,coordinates=p[0] if i<0 else [p] if geom=='Polygon' else p)))
for id,n,ids in [(10886394,'팔정도',[268230141,272226351,272226353,272226355,272226358,272226361,272226363,272226364,272226366]),(10886402,'만해광장',[268230314,783740004])]:
 rings=[]
 for j,way in enumerate(ids):
  p=D[way][1]
  assert p[0]==p[-1]
  if (sum(a*d-b*c for (a,b),(c,d) in zip(p,p[1:]))>0)==bool(j):p=p[::-1]
  rings.append(p)
 features.append(dict(type='Feature',properties={'layer':'square','id':id,'name':n,'outer_way':ids[0]},geometry=dict(type='Polygon',coordinates=rings)))
geo=dict(type='FeatureCollection',name='Dongguk Seoul | OpenStreetMap contributors | ODbL 1.0',attribution='https://www.openstreetmap.org/copyright',features=features)
def dump(o):return json.dumps(o,ensure_ascii=False,separators=(',',':'))
print(collections.Counter(f['properties']['layer'] for f in features),len(bg),len(dump(bg)))
open('../outputs/Dongguk-Seoul.geojson','w',encoding='utf8').write(dump(geo))
if __name__=='__main__':
 page=open('map.tpl',encoding='utf-8-sig').read().replace('__GEO__',dump(geo)).replace('__BG__',dump(bg)).replace('__PINS__',dump(P))
 open('../outputs/Dongguk-Map.html','w',encoding='utf8').write(page)
