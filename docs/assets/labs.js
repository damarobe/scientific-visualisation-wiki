const ns='http://www.w3.org/2000/svg';
function el(tag,props={},s=''){const e=document.createElementNS(ns,tag);for(const [k,v] of Object.entries(props))e.setAttribute(k,v);e.textContent=s;return e}
class VizLab extends HTMLElement{
 connectedCallback(){
 const id=+this.dataset.id;
 this.innerHTML='<label>Step <input type="range" min="1" max="12" value="1"></label> <output></output><svg viewBox="0 0 640 205" role="img"></svg><div class="tools">'+['Play','Pause','Step forward','Replay','Reset'].map(x=>'<button type="button">'+x+'</button>').join('')+'</div><p class="readout"></p>';
 const svg=this.querySelector('svg'),slider=this.querySelector('input'),out=this.querySelector('output'),caption=this.querySelector('p');let timer;
 const stop=()=>clearInterval(timer);
 function draw(){
 const t=+slider.value,x=Array.from({length:72},(_,i)=>Math.round(30+15*Math.sin(i*.32)+6*Math.cos(i*.72))+(i===37?60:0)); let msg='';
 svg.replaceChildren();out.value=t+' / 12';
 const add=(tag,p,s)=>svg.append(el(tag,p,s)),bar=(x,y,w,h,fill='#228683')=>add('rect',{x,y,width:w,height:h,fill}),label=(x,y,s)=>add('text',{x,y,fill:'currentColor','font-size':15},s),dot=(cx,cy,r,fill)=>add('circle',{cx,cy,r,fill});
 if(id===1){const b=40+3*t;bar(50,65,200,18);bar(50,120,b*5,18);label(50,56,'Reference 40');label(50,112,'Observation '+b);msg='On the common scale the difference is '+(b-40)+' units.'}
 if(id===2){dot(140,106,20,'#228683');dot(390,106,20*Math.sqrt(t),'#d78d39');label(95,197,'Value 1');label(362,197,'Value '+t);msg='Radius ratio '+Math.sqrt(t).toFixed(2)+' gives an area ratio of '+t+'.'}
 if(id===3){let mean=0;for(let i=0;i<t;i++){mean+=x[i];bar(40+44*i,165-x[i]*2,28,x[i]*2)}mean/=t;bar(35,165-mean*2,540,2,'#d58c35');label(35,190,'Observations in arrival order');msg='Newest value '+x[t-1]+'. Sum '+x.slice(0,t).reduce((a,b)=>a+b,0)+' / '+t+' = '+mean.toFixed(2)+'. Gold line shows the current mean.'}
 if(id===4){for(let i=0;i<120;i++){let k=Math.floor(i*t/120);bar(30+4.8*i,55,5,85,'hsl(191,55%,'+(90-65*k/Math.max(1,t-1))+'%)')}label(30,165,'0');label(580,165,'1');msg=t+' equal-width intervals encode the continuous ramp. Each interval spans '+(1/t).toFixed(3)+' normalized units.'}
 if(id===5){const counts=Array(t).fill(0);x.forEach(v=>counts[Math.min(t-1,Math.floor(v*t/100))]++);const m=Math.max(...counts);counts.forEach((v,i)=>{const h=120*v/m;bar(32+i*570/t,155-h,560/t,h);label(33+i*570/t,150-h,v)});label(32,185,'Measurement 0–100');msg='Total '+x.length+' records. Highest bin count '+m+'. Vertical scale adjusts to the largest count.'}
 if(id===6){const u=(t-1)/11;bar(60,102,520,2);dot(60+520*u,103,13,'#d78d39');label(45,150,'x = 0');label(535,150,'x = 100');msg='Normalized time '+u.toFixed(3)+' gives interpolated position '+(100*u).toFixed(2)+'.'}
 if(id===7){for(let i=0;i<x.length;i+=t){const b=x.slice(i,i+t),mx=Math.max(...b),mn=Math.min(...b),avg=b.reduce((a,v)=>a+v,0)/b.length;bar(25+8*i,175-mx*1.6,Math.max(3,8*b.length-1),Math.max(2,(mx-mn)*1.6),'#77b9b1');dot(25+8*i+4*b.length,175-avg*1.6,3,'#9b5b13')}label(25,198,'Time →     vertical span = range     dot = mean');msg='Window '+t+' samples. Observed maximum '+Math.max(...x)+'. The range preserves the peak.'}
 if(id===8){const base=(t-1)*4;[50,60].forEach((v,i)=>{bar(180+180*i,165-(v-base)*2.2,70,(v-base)*2.2);label(198+180*i,158-(v-base)*2.2,v)});bar(95,165,440,2);label(80,192,'Baseline '+base);msg='Data ratio 60/50 = 1.20. Displayed length ratio '+((60-base)/(50-base)).toFixed(2)+'.'}
 caption.textContent=msg;svg.setAttribute('aria-label',msg);
 }
 const advance=()=>{slider.value=Math.min(12,+slider.value+1);draw();if(+slider.value===12)stop()};
 const play=()=>{stop();timer=setInterval(advance,680)};
 this.querySelectorAll('button').forEach((b,i)=>b.onclick=[play,stop,()=>{stop();advance()},()=>{slider.value=1;draw();play()},()=>{stop();slider.value=1;draw()}][i]);slider.oninput=()=>{stop();draw()};this.stop=stop;draw()
 }
 disconnectedCallback(){this.stop?.()}
}
customElements.define('viz-lab',VizLab);
document.querySelectorAll('[data-quiz]').forEach(form=>{form.onsubmit=e=>{e.preventDefault();let ok=form.querySelector('select,input').value.trim().toLowerCase()===form.dataset.quiz;form.querySelector('output').textContent=(ok?'Correct. ':'Try again. ')+form.dataset.why;if(ok)try{localStorage.setItem('t120.quiz.'+form.id,'1')}catch{}}});
const progress=document.querySelector('#progress');if(progress)try{progress.textContent=Object.keys(localStorage).filter(k=>k.startsWith('t120.quiz.')).length+' of 24 checks completed in this browser.'}catch{progress.textContent='Progress storage is unavailable.'}
const focusSelect=document.querySelector('#focus');
if(focusSelect){
 const byId=new Map(graph.nodes.map(n=>[n.id,n]));
 for(const n of graph.nodes)focusSelect.add(new Option(n.kind+' · '+n.label,n.id));
 function renderNetwork(){
 const id=focusSelect.value,edges=graph.edges.filter(e=>e[0]===id||e[1]===id),group=document.querySelector('#network');
 group.replaceChildren();
 const seen=new Set(),list=document.createElement('ul');
 for(const [a,b,r] of edges){let target=a===id?b:a,key=target+r;if(seen.has(key))continue;seen.add(key);
 const n=byId.get(target),li=document.createElement('li'),link=document.createElement('a');link.href=n.url;link.textContent=n.label;
 li.append(a===id?r+' → ':'← '+r+' · ',link);list.append(li)}
 const heading=document.createElement('h2');heading.textContent=byId.get(id).label;group.append(heading,list);
 }focusSelect.onchange=renderNetwork;renderNetwork()
}
const run=document.querySelector('#run');let runtime;
if(run)run.onclick=async()=>{const out=document.querySelector('#result');run.disabled=true;out.textContent='Loading Python…';try{if(!runtime){const {loadPyodide}=await import(new URL('python/pyodide.mjs',vendor));runtime=await loadPyodide({indexURL:new URL('python/',vendor).href})}out.textContent='';runtime.setStdout({batched:s=>out.textContent+=s+'\n'});await runtime.runPythonAsync(document.querySelector('#code').value)}catch(e){out.textContent+=String(e)}finally{run.disabled=false}};
if(focusSelect){
 const diagram=()=>{
 const id=focusSelect.value;
 const ids=[...new Set(graph.edges.filter(([a,b])=>a===id||b===id).map(([a,b])=>a===id?b:a))];
 const svg=el('svg',{viewBox:'0 0 640 '+(ids.length*52+30),role:'group','aria-label':'Local knowledge graph'}),cy=ids.length*26;
 const node=(key,x,y)=>{const n=graph.nodes.find(item=>item.id===key),a=el('a',{href:n.url,'aria-label':n.label}),short=n.label.length>31?n.label.slice(0,29)+'…':n.label;a.append(el('title',{},n.label),el('rect',{x,y:y-18,width:250,height:36,rx:5,fill:'#164959'}),el('text',{x:x+9,y:y+5,fill:'white','font-size':14},short));svg.append(a)};
 ids.forEach((k,i)=>svg.append(el('line',{x1:253,y1:cy,x2:370,y2:i*52+24,stroke:'#739b9c','stroke-width':2})));
 node(id,3,cy);ids.forEach((k,i)=>node(k,370,i*52+24));document.querySelector('#network').prepend(svg)};
 focusSelect.addEventListener('change',diagram);diagram()
}
const vendor=new URL('vendor/',document.currentScript.src);
function dependency(file){return new Promise((resolve,reject)=>{const s=document.createElement('script');s.src=new URL(file,vendor);s.onload=resolve;s.onerror=reject;document.head.append(s)})}
if(document.querySelector('.arithmatex'))dependency('tex-svg.js');
if(document.querySelector('.course-flow'))dependency('mermaid.min.js').then(()=>mermaid.run({nodes:document.querySelectorAll('.course-flow')}));
const projection=document.querySelector('#loadProjection');
if(projection)projection.onclick=async()=>{
 projection.disabled=true;const status=document.querySelector('#projectionStatus'),container=document.querySelector('#volume');
 try{
 await Promise.all([dependency('d3.min.js'),dependency('plotly-basic.min.js')]);
 const points=d3.range(45).map(i=>[Math.cos(i/7),i/22-1,Math.sin(i/7)]),T=await import(new URL('three.module.min.js',vendor)),scene=new T.Scene(),camera=new T.PerspectiveCamera(42,1.8,.1,100);
 camera.position.set(1.7,1.5,3.8);camera.lookAt(0,0,0);
 const geo=new T.BufferGeometry().setFromPoints(points.map(p=>new T.Vector3(...p))),shape=new T.Points(geo,new T.PointsMaterial({color:0x168781,size:.08}));
 scene.add(shape,new T.AxesHelper(1.35));let renderer;
 try{renderer=new T.WebGLRenderer({antialias:true,alpha:true});renderer.setSize(600,330);renderer.domElement.style.cssText='max-width:100%;height:auto';renderer.domElement.setAttribute('aria-label','Three-dimensional helix viewed at the selected rotation');container.append(renderer.domElement)}catch{status.textContent='WebGL unavailable. Explore the planar projection below.'}
 function redraw(){const a=+document.querySelector('#rotation').value*Math.PI/180;shape.rotation.y=a;if(renderer)renderer.render(scene,camera);
 Plotly.react('plane',[{x:points.map(p=>p[0]*Math.cos(a)+p[2]*Math.sin(a)),y:points.map(p=>p[2]*Math.cos(a)-p[0]*Math.sin(a)),text:points.map((_,i)=>'Record '+i),mode:'markers',marker:{color:'#197d7b'}}],{height:320,margin:{t:16,r:16,b:45,l:50},xaxis:{title:{text:'Rotated x'},range:[-1.2,1.2]},yaxis:{title:{text:'Rotated z'},range:[-1.2,1.2]}},{responsive:true,displayModeBar:false})}
 document.querySelector('#rotation').oninput=redraw;redraw()
 }catch(e){status.textContent='Could not load projection: '+e;projection.disabled=false}
};
