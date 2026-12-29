'use strict';
const $=s=>document.querySelector(s);
const canvas=$('#figure'), c=canvas.getContext('2d');
const frame=$('.orbit'), stage=$('.stage'), note=$('.note'), run=$('.run');
const chapters=[...document.querySelectorAll('.chapter')];
const buttons=[...document.querySelectorAll('[data-val]')];
const motion=matchMedia('(prefers-reduced-motion:reduce)');
const mobile=matchMedia('(max-width:780px) and (orientation:portrait),(max-width:599px)');
const tau=Math.PI*2, aqua='#8ee2db', gold='#ffcc91', cream='#fff8e7';
let scene=0,time=0,val=Number(buttons[0].dataset.val),playing=!motion.matches;
let visible=false,raf=0,last=0;
c.setTransform(2,0,0,2,0,0);
function line(x,y,x2,y2,col,w=1){
 c.beginPath();c.moveTo(x,y);c.lineTo(x2,y2);c.strokeStyle=col;c.lineWidth=w;c.stroke();
}
function dot(x,y,r,col,glow=0){
 c.shadowColor=col;c.shadowBlur=glow;c.fillStyle=col;c.beginPath();c.arc(x,y,r,0,tau);c.fill();c.shadowBlur=0;
}
function label(txt,x,y,col=cream,size=21,align='center',font='DM',weight=500){
 c.fillStyle=col;c.font=weight+' '+size+'px '+font+', sans-serif';c.textAlign=align;c.fillText(txt,x,y);
}
let seed=671;
function random(){seed=(seed*16807)%2147483647;return seed/2147483647}
const dust=Array.from({length:255},()=>[random()*700,random()*550,.3+random(),.06+.4*random()]);
function background(){
 c.clearRect(0,0,700,580);
 for(const [x,y,r,a] of dust) dot(x,y,r,'rgba(178,216,232,'+a+')');
}
// See demo/counts.csv and demo/reproduce.py. Each step halves the radius limit.
const counts={16:1342561896,64:343092842,256:86234522,1024:21577398};
const limits={16:'Full',64:'½',256:'¼',1024:'⅛'};
const format=v=>v.toLocaleString('en-US');
const estimate=x=>Math.round(.020058895 * 1024**4 / x);
function update(){
 const interactive=scene>=2;
 $('.modes').hidden=!interactive;
 run.hidden=scene===3;
 // A static bar chart replaces the globe in the final chapter.
 canvas.setAttribute('aria-label',interactive
  ? 'Wave groups under each radius limit. Full, 1,342,561,896. Half, 343,092,842. Quarter, 86,234,522. Eighth, 21,577,398.'
  : 'An illustration of three Rossby waves on a globe.');
 note.textContent=interactive
  ? limits[val]+' limit · '+format(counts[val])+' groups of waves'
  : 'Three Rossby waves · Illustration';
}
const R=214,cy=239;
const tilt=-.29, ct=Math.cos(tilt),st=Math.sin(tilt);
function project(a,b){
 const x=Math.sin(a)*Math.cos(b), y=Math.sin(b), z=Math.cos(a)*Math.cos(b);
 const v=y*ct-z*st;
 return [350+R*(x*.977-v*.213),cy-R*(v*.977+x*.213),z*ct+y*st];
}
// Orthographic graticule and illustrative wave ribbons on the visible hemisphere.
function path(n,point,col,w){
 c.beginPath();let was=false;
 for(let i=0;i<=n;i++){
  const [x,y,z]=point(i/n);
  if(z<0){was=false;continue}
  if(was)c.lineTo(x,y);else c.moveTo(x,y);
  was=true;
 }
 c.strokeStyle=col;c.lineWidth=w;c.stroke();
}
function globe(){
 const glow=c.createRadialGradient(350,cy,192,350,cy,270);
 glow.addColorStop(0,'#69c8d42e');glow.addColorStop(1,'#4fc2d100');
 dot(350,cy,270,glow);
 const surface=c.createRadialGradient(285,150,2,340,cy,235);
 surface.addColorStop(0,'#225267');surface.addColorStop(.84,'#0b2232');surface.addColorStop(.97,'#16424b');surface.addColorStop(1,'#37656b');
 dot(350,cy,R,surface);
 for(let i=0;i<120;i++){
  const theta=tau*i/120,dr=i%10?5:12;
  line(350+222*Math.cos(theta),cy+222*Math.sin(theta),350+(222+dr)*Math.cos(theta),cy+(222+dr)*Math.sin(theta),'#9adad45c',i%10?1:2);
 }
 for(let i=-8;i<=8;i++)path(110,u=>project(tau*(u-.5),i*tau/36),'#8ecfd741',1);
 for(let i=0;i<28;i++)path(65,u=>project(tau*i/28+.018*time,Math.PI*(u-.5)),'#8ecfd73b',1);
 for(let i=-23;i<=23;i++){
  const lat=i*.056;
  path(120,u=>{
   const a=tau*(u-.5);
   return project(a,lat+.075*Math.sin(a*4+2*lat+.15*time)+.048*Math.sin(a*6-4*lat+.08*time));
  },'rgba(149,227,230,'+(.08+.055*(1+Math.sin(i*12.58+1.6*i)))+')',1.3);
 }
 for(const [j,col] of [gold,aqua,'#fff5d9'].entries()){
  const wave=a=>project(a,.28-.37*j+.159*Math.cos((3+j)*a+.19*time+j*1.9)+.035*Math.sin(8*a+.1*time));
  for(const [size,alpha] of [[25,'0c'],[13,'1e'],[6,'48'],[2.6,'ff']]){
   path(220,u=>wave(tau*(u-.5)),col+alpha,size);
  }
  for(let i=0;i<16;i++){
   const [x,y,z]=wave((i/16)*tau-time*.105+j*.3);
   if(z>.012)dot(x,y,2.2*z+1,col,13);
  }
 }
 c.beginPath();c.arc(350,cy,R,0,tau);c.strokeStyle='#a5ece6aa';c.lineWidth=1.6;c.stroke();
}
function bars(){
 const pad=140;
 label('Groups below each radius limit',350,66,cream,36,'center','Newsreader',440);
 for(const [j,x] of [16,64,256,1024].entries()){
  const y=142+j*87,w=469*counts[x]/counts[16];
  label(limits[x],pad-18,y+6,x===val?gold:cream,29,'right');
  label(format(counts[x]),pad,y-21,x===val?gold:cream,25,'left');
  c.fillStyle='#233e4a';c.fillRect(pad,y-8,469,16);
  c.fillStyle=x===val?gold:'#79c7c5';c.fillRect(pad,y-8,w,16);
 }
}
function draw(){
 background();
 if(scene===3)bars();else globe();
 const x=scene>=2?val:1024;
 if(scene===1){
  label('Two waves can give a third',350,504,cream,35,'center','Newsreader',420);
  label('a push at just the right moment.',350,548,gold,35,'center','Newsreader',420);
  return;
 }
 const small=n=>(n/1e6).toFixed(2)+' million';
 const display=n=>scene<2?small(n):format(n);
 label('Formula',192,497,aqua,25);
 label('Computer count',508,497,gold,25);
 line(350,476,350,553,'#97bac866',1.5);
 label(display(estimate(x)),192,548,cream,41,'center','Newsreader',450);
 label(display(counts[x]),508,548,cream,41,'center','Newsreader',450);
}
function refresh(){
 for(const b of buttons) b.setAttribute('aria-pressed',Number(b.dataset.val)===val);
 run.classList.toggle('still',!playing);
 run.setAttribute('aria-label',playing?'Pause animation':'Play animation');
 update();
 draw();
}
function sync(){
 cancelAnimationFrame(raf);last=0;
 if(visible&&playing&&scene!==3&&!document.hidden) raf=requestAnimationFrame(tick);
}
function tick(now){
 if(!last||now-last>=32){
  if(last) time+=Math.min(.09,(now-last)*.001);
  last=now;draw();
 }
 raf=requestAnimationFrame(tick);
}
function scrollStory(){
 const top=frame.getBoundingClientRect().top;
 const progress=mobile.matches?Math.min(1,Math.max(0,1-top/165)):0;
 frame.style.setProperty('--p',progress);
 const point=mobile.matches?innerHeight*.69:innerHeight*.51;
 const next=chapters.filter(el=>el.getBoundingClientRect().top<=point).length;
 if(scene!==next){scene=next;refresh();sync()}
}
buttons.forEach(b=>b.addEventListener('click',()=>{val=Number(b.dataset.val);refresh()}));
run.addEventListener('click',()=>{playing=!playing;refresh();sync()});
motion.addEventListener('change',()=>{playing=!motion.matches;refresh();sync()});
document.addEventListener('visibilitychange',sync);
new IntersectionObserver(([row])=>{visible=row.isIntersecting;sync()}).observe(frame);
addEventListener('resize',scrollStory);
addEventListener('scroll',scrollStory,{passive:true});
refresh();scrollStory();
document.fonts.ready.then(()=>{draw();canvas.dataset.ready='true'});
