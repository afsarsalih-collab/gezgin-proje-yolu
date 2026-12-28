const {createCanvas,loadImage,GlobalFonts}=require('@napi-rs/canvas');const fs=require('fs');const d3=require('d3-geo');const topo=require('topojson-client');
const S=require('path').join(__dirname,'..')+'/';
GlobalFonts.registerFromPath(S+'ch/fonts/ArchivoBlack-Regular.ttf','Blk');GlobalFonts.registerFromPath(S+'ch/fonts/Archivo.ttf','Arc');GlobalFonts.registerFromPath(S+'ch/fonts/Newsreader.ttf','News');GlobalFonts.registerFromPath(S+'ch/fonts/Newsreader-Italic.ttf','NewsI');
const W=1920,H=1080,INK='#14130f',PAPER='#efebe1',RED='#d3261b',DIM='#8b857a';
const cv=createCanvas(W,H),c=cv.getContext('2d');
const cl=(x,a=0,b=1)=>Math.max(a,Math.min(b,x)),lerp=(a,b,p)=>a+(b-a)*p,io=p=>{p=cl(p);return p*p*(3-2*p)},out=p=>1-Math.pow(1-cl(p),3),seg=(t,a,d)=>cl((t-a)/d);
function rng(s){return()=>{s|=0;s=s+0x6D2B79F5|0;let t=Math.imul(s^s>>>15,1|s);t=t+Math.imul(t^t>>>7,61|t)^t;return((t^t>>>14)>>>0)/4294967296}}
const I={};async function load(){for(const f of fs.readdirSync(S+'img'))if(f.endsWith('.jpg')){I[f.slice(0,-4)]=await loadImage(S+'img/'+f)}}
const bg=k=>{c.fillStyle=k;c.fillRect(0,0,W,H)};
function txt(s,x,y,size,o={}){c.save();c.font=`${o.w?o.w+' ':''}${size}px ${o.f||'Blk'}`;c.fillStyle=o.c||PAPER;c.textAlign=o.a||'left';c.textBaseline=o.b||'alphabetic';if(o.ls)c.letterSpacing=o.ls+'px';c.globalAlpha=(o.o??1)*c.globalAlpha;c.fillText(s,x,y);const m=c.measureText(s).width;c.restore();return m}
// full-bleed picture; a,b=[cx,cy,w] fractions of the picture
function pic(n,a,b,p,o={}){const im=n.width?n:I[n];const e=o.lin?p:io(p);let w=lerp(a[2],b[2],e)*im.width,h=w*9/16;if(h>im.height){h=im.height;w=h*16/9}let x=lerp(a[0],b[0],e)*im.width-w/2,y=lerp(a[1],b[1],e)*im.height-h/2;x=cl(x,0,im.width-w);y=cl(y,0,im.height-h);c.save();if(o.o!=null)c.globalAlpha=o.o;if(o.flt)c.filter=o.flt;c.drawImage(im,x,y,w,h,0,0,W,H);c.restore();if(o.shade){c.fillStyle=`rgba(15,14,10,${o.shade})`;c.fillRect(0,0,W,H)}}
// photographic print lying on the page
function print(n,cr,x,y,w,rot=0,o={}){const im=I[n];const sx=cr[0]*im.width,sy=cr[1]*im.height,sw=cr[2]*im.width,sh=cr[3]*im.height,h=w*sh/sw;c.save();c.translate(x,y);c.rotate(rot);c.shadowColor='rgba(0,0,0,.45)';c.shadowBlur=50;c.shadowOffsetY=18;c.fillStyle=o.bd||'#f8f5ec';const m=o.m??16;c.fillRect(-w/2-m,-h/2-m,w+2*m,h+2*m);c.shadowColor='transparent';c.drawImage(im,sx,sy,sw,sh,-w/2,-h/2,w,h);c.restore()}
function label(s,t=9){c.save();c.globalAlpha=io(t/0.5);c.font='500 26px Arc';const w=c.measureText(s).width;c.fillStyle='rgba(20,19,15,.78)';c.fillRect(W-60-w-32,56,w+32,48);c.restore();c.save();c.globalAlpha=io(t/0.5);txt(s,W-60-16,89,26,{f:'Arc',w:500,a:'right'});c.restore()}
function tab(year,t){const e=out(t/0.6);c.save();c.translate(60,lerp(-190,0,e));c.shadowColor='rgba(0,0,0,.35)';c.shadowBlur=24;c.fillStyle=PAPER;c.fillRect(0,0,190,150);c.shadowColor='transparent';c.fillStyle=RED;c.fillRect(0,0,190,48);txt('JANUARY 1',95,34,24,{f:'Arc',w:700,a:'center'});txt(String(year),95,122,String(year).length>5?44:62,{c:INK,a:'center'});c.restore()}
// big tear-off calendar page
function page(mon,day,x,y,s,o={}){c.save();c.translate(x,y);c.rotate(o.rot||0);c.scale(s,s);c.globalAlpha*=o.o??1;c.shadowColor='rgba(0,0,0,.35)';c.shadowBlur=60;c.shadowOffsetY=24;c.fillStyle='#fbf9f2';c.fillRect(-330,-400,660,800);c.shadowColor='transparent';c.fillStyle=o.col||RED;c.fillRect(-330,-400,660,150);txt(mon,0,-298,86,{a:'center',c:'#fbf9f2'});c.fillStyle=INK;for(const q of[-200,200]){c.beginPath();c.arc(q,-385,13,0,7);c.fill()}txt(String(day),0,o.sub?190:240,String(day).length>1?430:540,{a:'center',c:INK});if(o.sub)txt(o.sub,0,330,o.ss||62,{f:'News',w:500,a:'center',c:o.sc||INK});c.restore()}
const R0=rng(7),ST=[...Array(900)].map(()=>[R0()*2-1,R0()*2-1,R0(),R0()]);
function stars(t,o=1,rot=0.008){c.save();c.translate(W/2,H/2);c.rotate(t*rot);for(const[x,y,m,k]of ST){const s=.9+m*m*m*3.2;c.globalAlpha=o*(.4+.6*m)*(.8+.2*Math.sin(t*2+k*40));c.fillStyle=k>.8?'#ffe9cf':'#eef1ff';c.beginPath();c.arc(x*1200,y*1200,s,0,7);c.fill()}c.restore()}
// maps
const wa=JSON.parse(fs.readFileSync(S+'ch/node_modules/world-atlas/countries-50m.json'));const CT=topo.feature(wa,wa.objects.countries).features;const byId={};CT.forEach(f=>byId[+f.id]=f);const LAND=topo.feature(wa,wa.objects.land),BOR=topo.mesh(wa,wa.objects.countries,(a,b)=>a!==b);
const proj=(lon,lat,k)=>d3.geoMercator().center([lon,lat]).scale(k).translate([W/2,H/2]).clipExtent([[-50,-50],[W+50,H+50]]);
function map(pr,o={}){const g=d3.geoPath(pr,c);bg(o.sea||'#1d2a2e');c.beginPath();g(LAND);c.fillStyle=o.land||'#3a4a48';c.fill();if(o.bor!==0){c.beginPath();g(BOR);c.strokeStyle=o.sea||'#1d2a2e';c.lineWidth=1.6;c.stroke()}return g}
function shape(pr,id,col,al=1){const g=d3.geoPath(pr,c);c.save();c.globalAlpha*=al;c.beginPath();g(byId[id]);c.fillStyle=col;c.fill();c.restore()}
function dot(pr,ll,s,o={}){const[x,y]=pr(ll);const p=o.p??1;c.save();c.globalAlpha=cl(p*2);c.fillStyle=o.c||RED;c.beginPath();c.arc(x,y,12*out(p),0,7);c.fill();c.strokeStyle=o.c||RED;c.lineWidth=4;c.beginPath();c.arc(x,y,12+22*out(p),0,7);c.stroke();if(s)txt(s,x+(o.dx??46),y+(o.dy??14),o.s||44,{f:'Arc',w:700,a:o.a});c.restore()}
function arcp(pr,a,b,p,o={}){const it=d3.geoInterpolate(a,b);c.save();c.strokeStyle=o.c||RED;c.lineWidth=o.w||7;c.lineCap='round';if(o.dash)c.setLineDash(o.dash);c.beginPath();for(let i=0;i<=60*p;i++){const q=pr(it(i/60));i?c.lineTo(...q):c.moveTo(...q)}c.stroke();c.restore()}
const G=createCanvas(W/2,H/2);{const g=G.getContext('2d'),d=g.createImageData(W/2,H/2),r=rng(3);for(let i=0;i<d.data.length;i+=4){d.data[i]=d.data[i+1]=d.data[i+2]=r()*255;d.data[i+3]=16}g.putImageData(d,0,0)}
let VG=c.createRadialGradient(W/2,H/2,620,W/2,H/2,1180);VG.addColorStop(0,'rgba(0,0,0,0)');VG.addColorStop(1,'rgba(0,0,0,.36)');
function finish(f){const r=rng(f);c.fillStyle=VG;c.fillRect(0,0,W,H);c.drawImage(G,-r()*200,-r()*200,W+200,H+200)}
module.exports={loadImage,fs,S,W,H,INK,PAPER,RED,DIM,cv,c,cl,lerp,io,out,seg,rng,I,load,bg,txt,pic,print,label,tab,page,stars,proj,map,shape,dot,arcp,byId,d3,finish}
