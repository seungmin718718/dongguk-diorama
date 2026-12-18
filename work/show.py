import json
data=json.load(open('osm.json'))
for i,t,p in data:
 n=t.get('name','')
 if any(k in n for k in ['동국','신공학','명진','정각','중앙도서','팔정','학림','상록','혜화','원흥','만해','과학관','남산학','법학관','정보문화','다향관','학술관','문화관','금강관','체육관','계산관','학생회관','본관','사회과학','경영관','박물관']):
  print(i,n,t.get('building',''),len(p),next(x for x in p if x))
