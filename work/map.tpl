<!doctype html><html lang="ko"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>동국대학교 서울캠퍼스 | 좌표 지도</title>
<style>
*{box-sizing:border-box}body{margin:0;font:14px/1.5 "Malgun Gothic",sans-serif;color:#203637;display:flex;height:100dvh;overflow:hidden;--rust:#c74a18;--teal:#175953}button,input{font:inherit;color:inherit}button{cursor:pointer;background:white;border:0;font-weight:700;border-radius:10px;padding:10px 13px}button:hover{background:#f3f4ee}button[aria-pressed=true]{background:var(--teal);color:white}aside{background:#fff;display:flex;flex-direction:column;width:310px;z-index:2;box-shadow:2px 0 12px #40584412}header{padding:25px 21px 12px}small{color:var(--rust);font:bold 11px Arial;letter-spacing:1.7px}h1{font-size:24px;letter-spacing:-1.5px;margin:4px 0 17px}input{border:1px solid #d4dedb;border-radius:10px;padding:11px;width:100%;background:#f8faf8}#filters{display:flex;gap:5px;margin-top:12px}#filters button{font-size:12px;padding:7px 10px;border:1px solid #d8dfde}#list{overflow:auto;flex:1;padding:0 13px;scrollbar-width:thin}#list button{display:flex;align-items:center;gap:12px;width:100%;text-align:left;padding:11px 10px}b.num{font:600 12px Arial;color:#688684}#list button[aria-pressed=true] b,#list button[aria-pressed=true] em{color:white}em{font:12px sans-serif;margin-left:auto;color:#9d4f2b}footer{border-top:1px solid #e6ebe9;padding:13px;display:flex;justify-content:space-around}footer button{font-size:13px;color:var(--teal)}
main{flex:1;position:relative;overflow:hidden;background:#f5f3ec}svg{height:100%;width:100%;touch-action:none;cursor:grab;display:block}svg:active{cursor:grabbing}svg text{pointer-events:none;font-weight:bold;text-anchor:middle;paint-order:stroke;stroke:white;stroke-linejoin:round;fill:#15393b}svg g[data-id]{cursor:pointer}g[data-id]:hover path{fill:#ecad80}g[data-id] text{pointer-events:auto}path{stroke-linejoin:round;stroke-linecap:round}.box{position:absolute;border:1px solid #20363712;box-shadow:0 3px 14px #213f3914;background:#fffffff5;border-radius:13px;padding:5px}.top{top:16px;left:16px;display:flex;gap:3px}.top button{font-size:13px}.zoom{right:16px;bottom:55px;display:grid}.zoom button{font-size:20px;padding:6px 12px}.north{position:absolute;right:26px;top:24px;font:700 13px Arial;text-align:center}.north div{clip-path:polygon(50% 0,100% 100%,50% 74%,0 100%);width:20px;height:26px;background:linear-gradient(90deg,var(--rust) 50%,#773919 50%);margin-top:3px}#key{bottom:39px;left:15px;padding:10px 13px;font-size:12px;display:flex;gap:12px;flex-wrap:wrap;max-width:80%}i{display:inline-block;width:13px;height:9px;background:var(--c);border-radius:2px;margin-right:5px}a{color:var(--teal)}#source{position:absolute;right:0;bottom:0;background:#fffc;font-size:11px;padding:3px 9px}#scale{position:absolute;left:17px;bottom:8px;font:bold 11px Arial;text-align:center;border:2px solid;border-top:none}#detail{top:78px;left:16px;width:255px;padding:16px;font-size:13px}h2{margin:0 0 7px;font-size:19px}#detail button,dialog button{float:right;padding:1px 8px;font-size:18px}dialog{width:min(480px,92vw);border:0;border-radius:20px;color:inherit;padding:24px;line-height:1.7}dialog::backdrop{background:#17353150}#mobile{display:none}.warn{color:#a33f0e}
@media(max-width:780px){body{flex-direction:column}aside{width:100%;height:61px}h1{margin:0;font-size:19px}header{padding:14px 15px}#mobile{display:block;float:right;padding:5px 10px;background:#eef4f0}aside:not(.open) :is(#list,footer,input,#filters),header small{display:none}aside.open{position:absolute;height:75dvh}aside.open+main{margin-top:61px}input{margin-top:12px}.top{top:8px;left:8px}.top button{padding:8px;font-size:12px}.north{right:14px;top:12px}#key{font-size:10px;gap:6px;bottom:35px;padding:7px}#source{font-size:9px}.zoom{right:8px;bottom:38px}#detail{top:60px;left:8px;width:220px;padding:10px}#scale{bottom:12px}}
</style><aside><header><button id="mobile">장소 목록</button><small>DONGGUK · SEOUL</small><h1>동국대학교 서울캠퍼스</h1><input id="search" type="search" placeholder="건물명 또는 학교 지도 번호" aria-label="장소 검색"><div id="filters"><button>전체</button><button>외곽선 연결</button><button>확인 필요</button></div></header><div id="list"></div><footer><button id="about">검증 방법</button><button id="export">GeoJSON ↓</button></footer></aside>
<main><svg id="map" role="img" aria-label="북쪽이 위인 동국대 서울캠퍼스 지도"></svg><div class="box top"><button id="home">전경</button><button id="compare">학교 지도 대조</button><button id="paths">보행로</button><button id="help" aria-label="검증 방법">ⓘ</button></div><div class="north">N<div></div></div><div class="box zoom"><button id="plus" aria-label="확대">+</button><button id="minus" aria-label="축소">−</button></div><div class="box" id="key"></div><div id="scale"></div><div id="source"><a href="https://www.openstreetmap.org/copyright" target="_blank">© OpenStreetMap contributors</a> · <a href="https://download.bbbike.org/osm/bbbike/Seoul/" target="_blank">BBBike</a> · <a href="https://www.dongguk.edu/campus/map/seoul" target="_blank">동국대 공식 지도 ↗</a></div><div id="detail" class="box" hidden></div></main>
<dialog id="info"><button onclick="this.parentNode.close()">×</button><h2>두 지도를 어떻게 맞췄나요?</h2>
<p>OSM 서울 자료에서 동국대 경계와 건물 31개, 광장 2개, 주변 길을 추출했습니다. 북쪽을 위로 두고 경도 127°, 위도 37.558°를 원점으로 미터 단위로 변환했습니다.</p>
<p>학교 지도에서 읽은 표식과 OSM 도형 중심 등 12곳을 기준으로 화면의 축척과 위치를 맞췄습니다. <b>학교 지도 대조</b>를 켜면 기준점과 나머지 표식을 구분할 수 있습니다. 학교 표식은 화면에서 읽은 근삿값입니다.</p>
<p>기준점을 제외한 18개 표식 중 16개가 대응하는 건물·운동장 안에 있고, 2개는 경계에서 1m 이내입니다. 같은 건물에 여러 표식이 있습니다. 혜화문은 별도로 약 36m 차이가 납니다. <b>실제 위치의 정확도를 보증하는 수치가 아닙니다.</b></p>
<p>확인 필요에는 개별 윤곽 미확인, 통합 건물, 이름 추정과 출입구가 포함됩니다. 교외 충무로 영상센터는 제외했습니다. 지도에서 확대하면 세부 명칭이 나타납니다.</p>
<p>GeoJSON은 OSM 원본 좌표와 일부 속성만 포함합니다. 표식 추정값은 제외했습니다. 길은 경계 내 꼭짓점이 있는 구간 전체이며, 계단과 승강기 표시는 현장 확인 전입니다. 이동 경로나 경사도 판정에는 사용할 수 없습니다.</p><a href="https://opendatacommons.org/licenses/odbl/1-0/" target="_blank">OSM 데이터 이용 조건 · ODbL 1.0</a></dialog>
<script>
const GEO=__GEO__,BG=__BG__,P=__PINS__,el=id=>document.getElementById(id),map=el('map'),fs=GEO.features
const pos=([x,y])=>[+(88357*(x-127)).toFixed(2),+(110988*(37.558-y)).toFixed(2)]
const paths=p=>'M'+p.join('L'),desc=f=>f.geometry.type==='Point'?'':f.geometry.type==='Polygon'?f.geometry.coordinates.map(p=>paths(p.map(pos))+'Z').join(''):paths(f.geometry.coordinates.map(pos))
const num=f=>f.properties.outer_way||f.properties.id,items=new Map(fs.map(f=>[num(f),f]))
let cx=60,cy=-30,z=1,fit=1,selected=0,compare=false,walk=true,filter=0
const note=j=>({3:'법학관과의 경계 미확인',4:'만해관 윤곽과 겹침 · 독립 경계 미확인',8:'사회과학관과 같은 윤곽',9:'경영관과 같은 윤곽',17:'이름 없는 건물에 위치로 대응',18:'계산관 A·B 구분 추정',22:'원흥관 통합 윤곽',23:'원흥관 통합 윤곽',40:'두 지도 간 위치 차이 약 36m',41:'출입구 기준점'})[j]||(!P[j-1][4]?'학교 표식만 확인':'')
const key=[26,28,1,2,5,6,9,8,16,19,22,37,32,15,11,39,40,41,27,29,13,25,3,10,12,4,7,14,17,18,20,21,23,24,30,31,33,34,35,36,38]
function esc(s){return String(s).replaceAll('&','&amp;').replaceAll('<','&lt;').replaceAll('>','&gt;')}
function list(){
 let s=el('search').value.trim().replaceAll(' ','')
 el('list').innerHTML=P.filter(([j,n,,,i])=>(!s||n.includes(s)||+s===j||j===40&&'중문'.includes(s))&&(!filter||(filter===1?i>0:note(j)))).map(([j,n,,,i])=>'<button data-id="'+j+'" aria-pressed="'+(j===selected)+'"><b class="num">'+('0'+j).slice(-2)+'</b>'+n+'<em>'+(note(j)?i<0?'출입구':!i?'표식만':'확인 필요':'')+'</em></button>').join('')||'일치하는 장소가 없습니다.'
 Array.from(el('filters').children).forEach((e,j)=>e.setAttribute('aria-pressed',j===filter))
}
function choose(j){
 selected=j;let [,name,x,y,id,d,cal]=P[j-1],o=items.get(id)?.properties
 cx=x;cy=y;z=Math.max(fit*2.7,Math.min(map.clientWidth/185,map.clientHeight/175));if(map.clientWidth<550)cy-=40/z
 document.querySelector('aside').classList.remove('open');el('mobile').textContent='장소 목록'
 el('detail').hidden=false;el('detail').innerHTML='<button aria-label="닫기" onclick="resetDetail()">×</button><h2>'+name+'</h2>'+(note(j)?'<div class="warn">'+note(j)+'</div>':'')+(id?'<a target="_blank" href="https://www.openstreetmap.org/'+(id<0?'node/':o.outer_way?'relation/':'way/')+Math.abs(o.id)+'">OSM '+(o.name||'미명명')+' ↗</a><br>'+(cal?'정렬 기준점':id<0?'출입구 표식 간 약 '+Math.round(d)+'m':d===0?'학교 표식이 윤곽 안에 있음':'학교 표식이 윤곽 밖 1m 이내'):'독립된 OSM 도형 연결 보류')
 list();draw()
}
function resetDetail(){selected=0;el('detail').hidden=true;list();draw()}
function home(){fit=Math.min(map.clientWidth/635,map.clientHeight/635);z=fit;cx=60;cy=-30;resetDetail()}

const bg=BG.sort(([a],[b])=>Number(a==='road')-Number(b==='road')).map(([k,p])=>'<path d="'+paths(p)+'" fill="'+({building:'#e6e3db',green:'#dbe7d1',pitch:'#d2e3cb'}[k]||'none')+'" stroke="'+(k==='road'?'#fff':k==='building'?'#d9d6cc':'none')+'" stroke-width="'+(k==='road'?6:.42)+'"/>').join('')
let layers={}
for(let f of fs){let k=f.properties.layer;(layers[k]??=[]).push(f);f.d=desc(f)}
function draw(){
 let W=map.clientWidth/z,H=map.clientHeight/z,L=cx-W/2,T=cy-H/2
 map.setAttribute('viewBox',[L,T,W,H].join(' '))
 let out=bg,sel=P[selected-1]?.[4],add=(k,fill,s,w,extra='')=>{for(let f of layers[k])out+='<path fill-rule="evenodd" fill="'+fill+'" stroke="'+s+'" stroke-width="'+w+'" '+extra+' d="'+f.d+'"/>'}
 add('camp','#e4eddd','#88a493',.8,'stroke-dasharray="4 3"');add('parking','#d7dfd9','none',0);add('square','#f7e6c8','#d3c39e',.7);add('green','#bed8ae','none',0);add('pitch','#a2caa6','#fff',1)
 add('road','none','#d0d4cc',6.9);add('road','none','#fff',5.6)
 if(walk){add('walk','none','#fff',2.9);add('walk','none','#678f8e',1.25,'stroke-dasharray="2.6 2"')}
 for(let f of layers.building){
 let id=num(f),j=P.find(p=>p[4]===id)?.[0],active=id===sel
 out+='<g '+(j?'data-id="'+j+'"':'')+'><path d="'+f.d+'" transform="translate(.9 1.6)" fill="#26474633"/><path d="'+f.d+'" fill="'+(active?'#ed905c':j?'#acc8c9':'#c8d1cf')+'" stroke="'+(active?'#bf4308':'#587e82')+'" stroke-width="'+(active?1.6:.72)+'"/></g>'
 }
 if(walk){
 add('steps','none','#fff',3.9);add('steps','none','#b74923',3.2,'style="stroke-linecap:butt" stroke-dasharray="1.1 1"')
 for(let f of layers.lift){let [x,y]=pos(f.geometry.coordinates);out+='<circle cx="'+x+'" cy="'+y+'" r="'+6/z+'" fill="#514c87" stroke="white" stroke-width="'+1/z+'"/><text x="'+x+'" y="'+(y+3.5/z)+'" style="fill:white;font-size:'+10/z+'px">↕</text>'}}
 for(let f of layers.gate){let [x,y]=pos(f.geometry.coordinates);out+='<circle cx="'+x+'" cy="'+y+'" r="'+5/z+'" fill="#126254" stroke="white" stroke-width="'+1.5/z+'"/>'}
 let occupied=[],F=map.clientWidth<510?11:13
 function label(x,y,n,j,color,always=false){
 let w=(n.length*F+4)/z,h=(F+3)/z
 if(!always&&occupied.some(([a,b,c])=>Math.abs(x-a)<(c+w)/2&&Math.abs(y-b)<h))return
 occupied.push([x,y,w]);out+='<g '+(j?'data-id="'+j+'"':'')+'><text x="'+x+'" y="'+(y+F*.34/z)+'" style="font-size:'+F/z+'px;fill:'+color+';stroke-width:'+3.6/z+'px">'+n+'</text></g>'
 }
 if(selected){let [,n,x,y]=P[selected-1];label(x,y-12/z,n,selected,'#ae3c0b',true)}
 label(9,-43,'팔정도',0,'#856337')
 for(let j of key){
 let [,n,x,y,i,d,cal]=P[j-1],mark=compare||(!i&&(j<30||j===39||z>fit*1.4))||j===selected
 if(!i&&!mark)continue; if(mark){
 let color=compare&&cal?'#2958bc':i?'#c84c16':'#a14312'
 out+='<g data-id="'+j+'"><circle cx="'+x+'" cy="'+y+'" r="'+(j===selected?7:4.4)/z+'" stroke="'+(!i?'#ae440a':'white')+'" stroke-width="'+1.7/z+'" fill="'+(!i?'white':color)+'"/></g>'
 }
 if(j===selected||z<=fit*1.4&&key.indexOf(j)>23&&!compare&&i)continue
 label(x,y-(mark?11/z:0)+(j===28?9:0),n,j,i?'#173f44':'#98420c')
 }
 map.innerHTML=out
 el('compare').setAttribute('aria-pressed',compare);el('paths').setAttribute('aria-pressed',walk)
 let keys=compare?[['#2958bc','정렬 기준'],['#c84c16','비교 표식'],['#126254','OSM 출입구'],['#fff','윤곽 미연결']]:[['#acc8c9','건물'],['#f7e6c8','광장'],['#fff','학교 표식만']]
 if(walk&&!compare)keys.push(['#678f8e','보행로'],['#b74923','계단'],['#514c87','승강기'])
 el('key').innerHTML=keys.map(([c,s])=>'<span><i style="--c:'+c+';'+(c==='#fff'?'border:2px solid #ae440a;border-radius:50%':'')+'"></i>'+s+'</span>').join('')
 let m=[200,100,50,25,10,5,2,1].find(a=>a*z<105)||1
 el('scale').style.width=m*z+'px';el('scale').textContent=m+' m'
}
function zoom(f,x=0,y=0){let old=z;z=Math.max(fit*.7,Math.min(fit*14,z*f));cx+=x*(1/old-1/z);cy+=y*(1/old-1/z);draw()}
map.onwheel=e=>{e.preventDefault();zoom(Math.exp(-e.deltaY*.0014),e.clientX-map.getBoundingClientRect().left-map.clientWidth/2,e.clientY-map.getBoundingClientRect().top-map.clientHeight/2)}
let pts=new Map(),hit,moved=0,span=()=>{let [a,b]=pts.values();return Math.hypot(a.clientX-b.clientX,a.clientY-b.clientY)}
map.onpointerdown=e=>{hit=e.target.closest('[data-id]')?.dataset.id;map.setPointerCapture(e.pointerId);pts.set(e.pointerId,e);moved=pts.size>1?20:0}
map.onpointermove=e=>{let a=pts.get(e.pointerId);if(!a)return
 if(pts.size===2){let d=span();pts.set(e.pointerId,e);zoom(span()/Math.max(1,d));return}
 let x=e.clientX-a.clientX,y=e.clientY-a.clientY;moved+=Math.abs(x)+Math.abs(y);pts.set(e.pointerId,e);cx-=x/z;cy-=y/z;draw()}
map.onpointerup=e=>{pts.delete(e.pointerId);if(moved<5&&hit)choose(+hit)}
map.onpointercancel=e=>pts.delete(e.pointerId)
el('filters').onclick=e=>{if(e.target.tagName==='BUTTON'){filter=Array.from(e.currentTarget.children).indexOf(e.target);list()}}
el('search').oninput=list;el('search').onkeydown=e=>{if(e.key==='Enter')el('list').querySelector('button')?.click()}
el('list').onclick=e=>{let b=e.target.closest('button');if(b)choose(+b.dataset.id)}
el('home').onclick=home;el('plus').onclick=()=>zoom(1.4);el('minus').onclick=()=>zoom(1/1.4)
el('paths').onclick=()=>{walk=!walk;draw()};el('compare').onclick=()=>{compare=!compare;draw()}
el('help').onclick=el('about').onclick=()=>el('info').showModal()
el('mobile').onclick=e=>e.target.textContent=document.querySelector('aside').classList.toggle('open')?'닫기':'장소 목록'
el('export').onclick=()=>{let a=document.createElement('a');a.download='Dongguk-Seoul.geojson';a.href=URL.createObjectURL(new Blob([JSON.stringify(GEO,(k,v)=>k==='d'?undefined:v)],{type:'application/geo+json'}));a.click();setTimeout(()=>URL.revokeObjectURL(a.href),5000)}
onresize=home;home()
</script></html>
