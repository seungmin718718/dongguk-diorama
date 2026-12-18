from base import *
D={i:(t,p) for i,t,p in data}
pins=[
('명진관',828,850,268231222),('본관',745,668,270032443),('만해관',989,871,268231221),('법학관',998,722,0),('정각원',1043,906,268779564),('혜화관',1166,844,268782778),('혜화별관',1105,906,268782779),('경영관',1352,1004,268782777),('사회과학관',1303,855,268782777),('문화관',1384,813,270033366),('학술관',1468,763,270033367),('박물관',1247,724,268782780),('다향관',896,632,270032444),('금강관',850,439,0),('체육관',883,381,270032385),('학림관',807,277,268230580),('계산관A',701,238,272258961),('계산관B',642,327,272258960),('학생회관',546,319,270032386),('정보문화관Q',539,361,270032530),('정보문화관P',595,430,268230579),('원흥관1',601,552,270032663),('원흥관2',645,664,270032663),('원흥별관',598,643,270032664),('남산학사',489,692,268231939),('신공학관',573,763,268231941),('과학관',815,936,270032326),('중앙도서관',673,795,268231333),('상록원',757,1011,270031929),('반야관',967,321,0),('명심관',980,295,0),('만해광장',732,450,268230314),('만해동산',772,582,0),('코끼리상',901,742,0),('부처님 성상',866,731,0),('동국백년비',992,942,0),('대운동장',963,1098,270032667),('생활협동조합',764,1040,0),('정문',1380,1102,0),('혜화문',1379,673,-2772185607),('후문',701,200,-2771834434)]
def shape(i):return list(map(xy,D[i][1]))
def centroid(p):
 if len(p)==1:return p[0]
 edges=[(x*v-y*u,x+u,y+v) for (x,y),(u,v) in zip(p,p[1:])]
 return tuple(sum(e[0]*e[j] for e in edges)/(3*sum(e[0] for e in edges)) for j in (1,2))
cal=[1,5,12,13,15,16,19,21,27,28,32,41]
match=[(*centroid(shape(i)),x,y+12) for j,(n,x,y,i) in enumerate(pins,1) if j in cal]
def mean(g):return sum(g)/len(cal)
a,b,c,d=map(mean,zip(*match))
scale=sum((x-a)*(u-c)+(y-b)*(v-d) for x,y,u,v in match)/sum((x-a)**2+(y-b)**2 for x,y,u,v in match)
def proj(x,y):return [round(a+(x-c)/scale,1),round(b+(y-d)/scale,1)]
def dist(p,q):
 x,y=p
 if sum((b>y)!=(d>y) and x<(c-a)*(y-b)/(d-b)+a for (a,b),(c,d) in zip(q,q[1:]))%2:return 0
 def seg(a,b,c,d):
  dx=c-a;dy=d-b;v=max(0,min(1,((x-a)*dx+(y-b)*dy)/(dx**2+dy**2 or 1)))
  return math.hypot(x-a-dx*v,y-b-dy*v)
 return round(min([math.dist(p,q[0])]+[seg(*a,*b) for a,b in zip(q,q[1:])]),1)
P=[]
for j,(n,x,y,i) in enumerate(pins,1):
 pt=proj(x,y+12)
 P.append([j,n,*pt,i,dist(pt,shape(i)) if i else None,j in cal])
if __name__=='__main__':
 print(scale)
 for row in P:print(*row)

