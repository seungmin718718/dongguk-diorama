const grid=GRID,features=FEATURES,around=NEAR
let clamp=(x,a,b)=>max(a,min(x,b)),mix=(a,b,t)=>a+(b-a)*t
function terrain(x,z){
 let a=x*3600/88357+18,b=z*3600/110988+18.2,i=floor(a),j=floor(b)
 let row=y=>mix(grid[y][i],grid[y][i+1],a-i)
 return mix(row(j),row(j+1),b-j)-40
}
const ground=document.createElement('canvas');ground.width=ground.height=3072
let ctx=ground.getContext('2d',{willReadFrequently:true}),sx=3072/680,sz=3072/620
ctx.scale(sx,sz);ctx.translate(280,340);ctx.lineCap=ctx.lineJoin='round'
ctx.fillStyle='#ced6ab';ctx.fillRect(-280,-340,680,620)
function path(p,fill,stroke,w=1,dash=[]){
 ctx.beginPath();for(let [x,z] of p)ctx.lineTo(x,z)
 if(fill){ctx.fillStyle=fill;ctx.fill()}
 if(stroke){ctx.lineWidth=w;ctx.setLineDash(dash);ctx.strokeStyle=stroke;ctx.stroke()}
}
const layer=k=>features.filter(f=>f[0]===k)
for(let [k,p] of around)if(k==='green')path(p,'#8aac70')
for(let [k,p] of around)if(k==='road')path(p,null,'#adb1a4',6)
for(let [,p] of layer('camp'))path(p,'#bcd187','#9cb16c',1.6)
for(let [,p] of layer('square'))path(p,'#ead8b5','#fff0d6',1)
for(let [,p] of layer('green'))path(p,'#86af5a','#f9f2d8',.7)
for(let [,p] of layer('parking'))path(p,'#abb2af')
for(let [,p] of layer('pitch')){
 path(p,'#68b680','#f9f8e5',.7)
 if(p.length===5){
 let [a,b,c,d]=p,pt=(u,v)=>a.map((x,i)=>mix(mix(x,b[i],u),mix(d[i],c[i],u),v))
 for(let i=0;i<12;i+=2)path([pt(i/12,0),pt((i+1)/12,0),pt((i+1)/12,1),pt(i/12,1)],'#72be88')
 let line=(...points)=>path(points.map(q=>pt(...q)),null,'#fffde7',.5)
 line([.05,.07],[.95,.07],[.95,.93],[.05,.93],[.05,.07]);line([.5,.07],[.5,.93])
 for(let s of [1,-1])for(let [u,v] of [[.13,.25],[.05,.115]]){let i=.5-.45*s;line([i,.5-v],[i+s*u,.5-v],[i+s*u,.5+v],[i,.5+v])}
 line(...Array.from({length:49},(_,i)=>[.5+.074*cos(i*TAU/48),.5+.11*sin(i*TAU/48)]))
 }}
for(let [,p] of layer('road'))path(p,null,'#efead8',9)
for(let [,p] of layer('road'))path(p,null,'#828889',6.5)
for(let [,p] of layer('road'))path(p,null,'#f6db8f',.27,[3,3])
for(let [,p] of layer('walk'))path(p,null,'#efe4cb',2.65)
for(let [,p] of layer('steps')){path(p,null,'#c29369',3.1);path(p,null,'#fff2ce',3.1,[.4,.58])}
for(let [,p] of layer('building')){ctx.shadowColor='#2838218c';ctx.shadowBlur=18;path(p,'#8a8c75','#ded6bf',3);ctx.shadowBlur=0}
let pix=ctx.getImageData(0,0,3072,3072).data
const inside=(x,z,p)=>{let yes=false;for(let i=1;i<p.length;i++){let [a,b]=p[i-1],[c,d]=p[i];if((b>z)!=(d>z)&&x<(c-a)*(z-b)/(d-b)+a)yes=!yes}return yes}
const bound=layer('camp')[0][1]
for(let x=-280;x<400;x+=4)for(let z=-340;z<280;z+=4){
 let p=(u,v)=>[u,terrain(u,v),v],a=p(x,z),b=p(x,z+4),c=p(x+4,z+4),d=p(x+4,z)
 quad(a,b,c,d,white,2)
 for(let [u,v] of [[a,b],[b,c],[c,d],[d,a]])if((u[0]===v[0]&&[400,-280].includes(u[0]))||(u[2]===v[2]&&[280,-340].includes(u[2])))quad(u,[u[0],-30,u[2]],[v[0],-30,v[2]],v,'ab8664',5)
}
box(60,-34,-30,680,4,620,'655a50')
let surfaceEnd=data.length/10
const cross=(a,b,c)=>(b[0]-a[0])*(c[1]-a[1])-(b[1]-a[1])*(c[0]-a[0])
function ccw(p){
 let q=p.slice(0,-1)
 if(q.reduce((s,v,i)=>s+cross([0,0],v,q[(i+1)%q.length]),0)<0)q.reverse()
 return q
}
function cap(q,y,color){
 q=q.slice()
 while(q.length>2){
 let i=q.findIndex((b,i)=>{
 let a=q[(i+q.length-1)%q.length],c=q[(i+1)%q.length]
 return cross(a,b,c)>0&&!q.some(d=>d!==a&&d!==b&&d!==c&&cross(a,b,d)>=0&&cross(b,c,d)>=0&&cross(c,a,d)>=0)})
 if(i<0)break
 let v=k=>[q[k][0],y,q[k][1]]
 tri(v((i+1)%q.length),v(i),v((i+q.length-1)%q.length),color);q.splice(i,1)
 }}
function building(p,name,h,n,minor=false){
 let q=ccw(p),heights=q.map(([x,z])=>terrain(x,z)),low=min(...heights)-4,base=heights.reduce((a,b)=>a+b,0)/q.length,temple=name==='정각원'||name==='동국대종각'
 let top=max(base+h,max(...heights)+2),wall=temple?'9d4532':minor?'d8d4c9':/명진|과학|학림|다향|원흥|상록/.test(name)?'bc7457':/본관|혜화/.test(name)?'e5ceaa':'e5dfcd',modern=/신공학|문화관|도서관|경영/.test(name)
 cap(q,top,minor?'c8c7bd':temple?tile:'a5b3ae')
 for(let i=0;i<q.length;i++){
 let [x,z]=q[i],[u,v]=q[(i+1)%q.length],l=hypot(u-x,v-z),dx=(u-x)/l,dz=(v-z)/l
 if(l<.01)continue
 let V=(t,y,o)=>[x+dx*t+dz*o,y,z+dz*t-dx*o]
 function panel(a,b,y,Y,o,col,k=0){quad(V(b,y,o),V(a,y,o),V(a,Y,o),V(b,Y,o),col,k)}
 panel(0,l,low,top,0,wall)
 if(minor)continue
 panel(0,l,top-.45,top+.32,.1,cream);panel(0,l,top-.55,top-.45,.08,slate)
 quad(V(0,top+.32,.1),V(0,top+.32,-.45),V(l,top+.32,-.45),V(l,top+.32,.1),cream)
 let f=h/n,cols=floor(l/(modern?2.3:2.95))
 for(let j=0;j<n;j++){
 let y=top-(j+1)*f
 panel(0,l,y+.17,y+.41,.055,temple?'508579':cream)
 for(let a=0;a<cols;a++){
 let m=l/cols,o=(modern?.09:.18)*m,A=a*m+o,B=(a+1)*m-o
 panel(A,B,y+.82,y+f-.69,.085,temple?'347b65':pick(['475d70','546f80','5c7887']),r()<.48?1:0)
 panel(A,B,y+.69,y+.82,.12,cream)
 panel((A+B)/2-.05,(A+B)/2+.05,y+.82,y+f-.69,.11,stone)
 }}
 if(l>14){let m=l/2,t=terrain(...[V(m,0,0)[0],V(m,0,0)[2]])
 if(t+3.6<top){panel(m-2,m+2,t-.7,t+3,.18,slate);quad(V(m-2.7,t+3,.1),V(m-2.7,t+3,2.8),V(m+2.7,t+3,2.8),V(m+2.7,t+3,.1),cream)}}
 }
 if(temple){
 let [a,b]=q.map((a,i)=>[a,q[(i+1)%q.length]]).sort(([a,b],[c,d])=>hypot(d[0]-c[0],d[1]-c[1])-hypot(b[0]-a[0],b[1]-a[1]))[0]
 let w=hypot(a[0]-b[0],a[1]-b[1]),d=max(...q.map(c=>cross(a,b,c)/w))
 let V=(s,t,j)=>[a[0]+(b[0]-a[0])*s-(b[1]-a[1])*t*d/w,top+j,a[1]+(b[1]-a[1])*s+(b[0]-a[0])*t*d/w]
 for(let t of [-.15,1.15]){
 for(let i=0;i<20;i++){
 let U=(i,k)=>V(.5+(i/20-.5)*(1.2-.58*k),mix(t,.5,k),d*.36*k*k+1.35*(i/10-1)**6)
 for(let j=0;j<4;j++){let k=j/4;quad(U(i,k),U(i+1,k),U(i+1,k+.25),U(i,k+.25),i%2?slate:tile)}}
 }
 for(let s of [-.1,1.1])tri(V(s,-.15,1.35),V(s,1.15,1.35),V(s<0?.19:.81,.5,d*.36+1.35),tile)
 }else if(!minor){
 for(let j=0;j<5;j++){let [x,z]=pick(q),[a,b]=pick(q);x=(x+a)/2;z=(z+b)/2;if([1,-1].every(s=>inside(x+2.6*s,z+2,p)&&inside(x+2.6*s,z-2,p))){box(x,top,z,5,1.7,4,cream);box(x,top+1.7,z,5,.2,4,stone);drum(x,top+1.9,z,.94,.25,slate);break}}
 }}
for(let [,p,name,h,n] of layer('building'))building(p,name,h,n)
for(let [k,p] of around)if(k==='building'&&p.every(([x,z])=>x>-276&&x<396&&z>-336&&z<276))building(p,'',4+r()*8,2,true)
let architectureEnd=data.length/10
for(let i=0;i<6900;i++){
 let x=r()*666-273,z=r()*606-333,j=(floor((z+340)*sz)*3072+floor((x+280)*sx))*4
 if(![188,138,134,206].includes(pix[j])||pix[j+1]<=pix[j]||pix[j+2]>=180)continue
 let inner=inside(x,z,bound)
 if(!inner&&z<75&&x>-200&&r()<.94||inner&&r()<.41)continue
 let s=1.65+r()*2.65,y=terrain(x,z),pink=r()<(inner?.32:.09),color=pink?'ffb6c4':pick(['34725b','89af48','629447','58965b','477950','b4cc59']),k=pink?4:3
 drum(x,y-.6,z,.13*s,s*1.75,'755337',5,.09*s)
 orb(x,y+s*1.72,z,s,s*1.22,color,k,6)
 if(inner)orb(x+s*.53,y+s*1.4,z+.33*s,s*.8,s*.85,color,k,5)
}
let Y=terrain(16.7,-24.2)
for(let i=0;i<4;i++)drum(16.7,Y-.65+i*.5,-24.2,4-i*.6,1,stone,20)
orb(16.7,Y+2.2,-24.2,1.7,.8,gold);orb(16.7,Y+3.4,-24.2,1.2,1.65,gold);orb(16.7,Y+5.2,-24.2,.8,.95,gold)

