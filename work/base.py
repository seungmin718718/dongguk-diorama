import json,math,collections
data=json.load(open('osm.json'))
def xy(p):return (round((p[0]-127)*88357,2),round((37.558-p[1])*110988,2))
def center(p):return [round(sum(q)/len(q),1) for q in zip(*p)]
camp=next(list(map(xy,p)) for i,t,p in data if i==268230784)
def inside(q):
 x,y=q
 return sum((b>y)!=(d>y) and x<(c-a)*(y-b)/(d-b)+a for (a,b),(c,d) in zip(camp,camp[1:]))%2
if __name__=='__main__':
 print(camp)
 counter=collections.Counter()
 for i,t,p in data:
  if None in p:continue
  q=center(list(map(xy,p)))
  if inside(q):
   if 'highway' in t:counter[t['highway']]+=1
   if i>0 and ('building' in t or 'leisure' in t or t.get('area') or 'amenity' in t or 'name' in t and 'highway' not in t):print(i,q,t.get('name','-'),t.get('building',''),t.get('leisure',''),t.get('highway',''),t.get('building:levels',''))
 print(counter)
