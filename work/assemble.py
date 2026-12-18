from pathlib import Path
import json,math
from base import xy
geo=json.load(open('../outputs/Dongguk-Seoul.geojson',encoding='utf8'))
s=Path('../outputs/Dongguk.html').read_text(encoding='utf-8-sig')
bg=json.loads(Path('../outputs/Dongguk-Map.html').read_text(encoding='utf8').split('],')[-1]) if False else json.JSONDecoder().raw_decode(Path('../outputs/Dongguk-Map.html').read_text(encoding='utf8').split(',BG=')[1])[0]
F=[]
for f in geo['features']:
 t=f['properties'];g=f['geometry'];p=g['coordinates'];name=t.get('name','')
 if g['type']=='Point':continue
 p=p[0] if g['type']=='Polygon' else p
 n=int(t.get('building:levels',{'중앙도서관':5,'동국대 박물관':3,'정각원':1,'동국대종각':1}.get(name,1)))
 h=float(t.get('height',6 if name=='정각원' else n*3.65))
 F.append([t['layer'],list(map(xy,p)),name,h,n])
def cut(a,b,v):
 global s
 i=s.index(a);s=s[:i]+v+s[s.index(b,i):]
js=Path('site.js').read_text(encoding='utf-8-sig').replace('GRID',Path('h.json').read_text()).replace('FEATURES',json.dumps(F,ensure_ascii=False)).replace('NEAR',json.dumps(bg))
cut('function terrain','let count=data',js)
s=s.replace('uniform highp sampler2DShadow sm;', 'uniform highp sampler2DShadow sm;uniform sampler2D land;uniform float relief;')
s=s.replace('if(kind>2.5){','''if(kind>4.5){col=mix(vec3(.46,.34,.26),vec3(.8,.66,.48),.5+.45*sin(P.y*.55));}
else if(kind>2.5){''')
s=s.replace('vec3 col=color;','''vec3 col=color;
if(kind>1.5&&kind<2.5){
 col=texture(land,vec2((P.x+280.)/680.,(P.z+340.)/620.)).rgb;
 if(relief>0.5){
 float h=P.y+40.;
 vec3 tint=mix(vec3(.26,.60,.63),vec3(.90,.85,.50),smoothstep(35.,85.,h));
 tint=mix(tint,vec3(.79,.38,.18),smoothstep(85.,125.,h));
 col=mix(tint,col,.28);
 float width=max(.08,fwidth(h)*.65);
 col=mix(col,vec3(.18,.31,.26),.52*(1.-smoothstep(.01,width,abs(mod(h+2.5,5.)-2.5))));
 }
}''').replace('if(season==3.&&N.y','if(relief<.5&&season==3.&&N.y')
s=s.replace('function matrix(','''const land=g.createTexture()
g.activeTexture(g.TEXTURE1);g.bindTexture(T,land);g.texImage2D(T,0,g.RGBA,g.RGBA,g.UNSIGNED_BYTE,ground);g.generateMipmap(T);g.uniform1i(U('land'),1);g.activeTexture(g.TEXTURE0)
let relief=false,oldHour=870
function matrix(''').replace('/300,','/1000,').replace('matrix([0,0,0,a,b,284])','matrix([60,30,-30,a,b,990])').replace('g.drawArrays(g.TRIANGLES,0,count)','g.drawArrays(g.TRIANGLES,0,relief?surfaceEnd:count)').replace('g.uniform1f(U(\'season\'),season)',"g.uniform1f(U('relief'),+relief);g.uniform1f(U('season'),season)")
cut('const places=', 'let cam,target', """const stations=[['후문',-62.32,-290.13],['만해광장',-50.8,-165.6],['팔정도',13,-25]]
const places=[['전경',60,38,-30,-.42,.71,937],['팔정도',13,terrain(13,-25)+6,-25,2.81,.58,168],['명진관',-4,terrain(-4,36)+6,36,2.76,.48,149],['정각원',106,terrain(106,64)+5,64,-.61,.46,84],['중앙도서관',-82,terrain(-82,11)+10,11,1.08,.58,153],['후문',-62,terrain(-62,-290)+6,-290,3.12,.41,255],['신공학관',-131,terrain(-131,-8)+14,-8,-.73,.54,181],['위에서',60,34,-30,0,1.57,745]]
""")
s=s.replace('0.65:0.55','(i===7?.9:.64):.56').replace('max(10,min(680','max(35,min(2100').replace('y+=8;', 'y+=relief?1:10;')
s=s.replace('공식 캠퍼스맵을 참고해 지형과 건물 위치, 비율을 재구성한 감상용 모형입니다.','''<b>지형과 건물</b><br>서울 표고 격자 두 장을 이어 동서 약 25m, 남북 약 31m 간격의 값을 선형 보간했습니다. 수직 배율은 1배입니다. 숲과 건물의 영향이 섞일 수 있으며 계단·경사로 판단용으로는 부적합합니다. 단면은 세 곳을 잇는 직선 두 구간입니다.</p><p>교내 31개 건물은 OSM 윤곽을 사용했습니다. 높이가 없으면 층수나 추정치로 표현했습니다. 외벽, 옥상, 나무, 주변 건물 높이는 연출입니다. 법학관 등 개별 윤곽이 없는 곳은 분리하지 않았습니다.</p><p><a href="https://www.openstreetmap.org/copyright" target="_blank">© OpenStreetMap contributors · ODbL</a> / BBBike 서울<br><a href="https://registry.opendata.aws/terrain-tiles/" target="_blank">Mapzen Terrain Tiles · AWS</a> / SRTM · N37E126, N37E127''')
s=s.replace('</style>','''#landBtn{position:fixed;top:calc(4% + 65px);left:2.4%;padding:0 17px;height:39px;pointer-events:auto}#rel{position:fixed;bottom:13%;left:2.4%;width:min(325px,90vw);padding:14px 17px;background:#fffef7f2;border-radius:18px;box-shadow:0 3px 18px #00334422;font-size:12px}#rel svg{width:100%;height:75px;display:block;stroke:none}#rel p{margin:4px 0;color:#566563;font-size:11px}#rel div{display:flex;justify-content:space-between}#rel b{font-size:14px}#legend{height:6px;margin:7px 0 3px;border-radius:8px;background:linear-gradient(90deg,#429da0,#e7db80,#c86230)}#credits{position:fixed;right:12px;bottom:3px;font:10px Arial;color:#3c514d;background:#ffffffb5;padding:2px;border-radius:4px;text-decoration:none}#nav{max-width:calc(100vw - 345px)}@media(max-width:1000px){#landBtn{top:121px}#nav{max-width:96vw}#rel{bottom:135px}}@media(max-height:640px){#rel{width:230px;bottom:105px}#rel svg{height:42px}#rel p{display:none}}@media(max-width:520px){#landBtn{top:100px}#rel{bottom:122px}#rel svg{height:56px}#rel p{display:none}}
</style>''')
s=s.replace('<aside>', '''<button id="landBtn" class="bar" aria-pressed="false">등고선 · 지형 단면</button><section hidden id="rel"></section><a id="credits" href="https://www.openstreetmap.org/copyright" target="_blank">© OpenStreetMap contributors · Mapzen</a><aside>''')
s=s.replace('requestAnimationFrame(frame)\n</script>',"""const profile=[]
for(let i=1;i<stations.length;i++){
 let [,a,b]=stations[i-1],[,x,z]=stations[i],off=profile.at(-1)?.[0]||0
 for(let j=0;j<=80;j++){let t=j/80;profile.push([off+t*hypot(x-a,z-b),40+terrain(mix(a,x,t),mix(b,z,t))])}
}
let pts=profile.map(([d,h])=>[d/profile.at(-1)[0]*290,70-(h-35)*.99])
$('rel').innerHTML='<b>후문 → 팔정도 · 약 '+Math.round(profile.at(-1)[1]-profile[0][1])+' m 상승</b><p>세 지점을 직선으로 연결한 지형 단면</p><svg viewBox="0 0 290 75" preserveAspectRatio="none"><path fill="#cfe4cf" d="M0 75L'+pts.join('L')+'L290 75Z"/><path stroke="#26665d" stroke-width="2" d="M'+pts.join('L')+'"/>'+[0,80,161].map(i=>'<circle cx="'+pts[i][0]+'" cy="'+pts[i][1]+'" r="3.5" fill="#b14322"/>').join('')+'</svg><div>'+stations.map(([n,x,z])=>'<span>'+n+' '+Math.round(40+terrain(x,z))+'m</span>').join('')+'</div><div id="legend"></div><div>35m<span>등고선 간격 5m</span>125m</div>'
$('landBtn').onclick=()=>{relief=!relief;$('landBtn').setAttribute('aria-pressed',relief);$('rel').hidden=!relief;lastLight=-1;dirty=true;if(relief){oldHour=minute;play(false);minute=810;stop();target=[55,38,-35,1.33,.56,max(880,590*innerWidth/innerHeight)]}else{minute=oldHour;go(0)}}
requestAnimationFrame(frame)
</script>""")
s=s.replace('let pts=profile','let pts=profile')
Path('../outputs/Dongguk-Terrain.html').write_text(s,encoding='utf8')

