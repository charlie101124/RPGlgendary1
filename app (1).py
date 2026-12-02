import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(page_title="LAST SCHOOL | 마지막 등교", page_icon="🔦", layout="wide")
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=IBM+Plex+Mono:wght@400;500&family=Orbitron:wght@500;700;900&display=swap');
.stApp{background:#07090d;color:#e7eaf0}
header,footer{visibility:hidden}
.block-container{padding:1.1rem 1.4rem 1rem;max-width:1500px}
h1{font-family:Orbitron, sans-serif;letter-spacing:.16em;font-size:clamp(1.6rem,4vw,2.6rem)!important}
.kicker{font:11px 'IBM Plex Mono';letter-spacing:.3em;color:#bca16b}
.sub{color:#9ca6b5;font:13px 'IBM Plex Mono';letter-spacing:.04em}
div[data-testid="stMarkdownContainer"] p{margin-bottom:.35rem}
</style>
""", unsafe_allow_html=True)
st.markdown('<div class="kicker">NIGHT SHIFT // 00:17 AM</div>', unsafe_allow_html=True)
st.markdown("# LAST SCHOOL")
st.markdown('<div class="sub">마지막 등교 — 아무도 없는 학교에서, 너를 기다리는 무언가.</div>', unsafe_allow_html=True)
st.write("")

GAME = r"""
<div id="ls-root" style="position:relative;width:100%;height:min(78vh,820px);min-height:590px;background:#030509;border:1px solid #29313d;border-radius:12px;overflow:hidden;font-family:Arial,sans-serif">
 <canvas id="ls-canvas" style="width:100%;height:100%;display:block"></canvas>
 <div id="ls-hud" style="position:absolute;inset:0;pointer-events:none;color:#eef1f5">
  <div style="position:absolute;left:18px;top:16px;padding:12px 15px;background:#080c13d9;border:1px solid #ffffff22;border-radius:7px;min-width:220px">
   <div style="font:10px monospace;letter-spacing:2px;color:#aeb9c9">CURRENT OBJECTIVE</div>
   <div id="ls-objective" style="font-size:14px;font-weight:700;margin-top:6px">학교에서 열쇠 3개를 찾아라</div>
   <div id="ls-keys" style="font:12px monospace;color:#d6b66d;margin-top:8px">KEYS  [ 0 / 3 ]</div>
  </div>
  <div style="position:absolute;right:18px;top:16px;text-align:right;padding:10px 13px;background:#080c13d9;border:1px solid #ffffff22;border-radius:7px">
   <div style="font:10px monospace;letter-spacing:2px;color:#aeb9c9">THREAT LEVEL</div>
   <div id="ls-threat" style="font:13px monospace;margin-top:5px;color:#9fb4a3">LOW // QUIET</div>
  </div>
  <div style="position:absolute;left:50%;top:50%;transform:translate(-50%,-50%);font:20px monospace;color:#ffffff9c">+</div>
  <div id="ls-prompt" style="position:absolute;left:50%;bottom:16%;transform:translateX(-50%);padding:10px 17px;border:1px solid #ffffff22;border-radius:5px;background:#070a10d9;font-size:13px;text-align:center;max-width:85%">화면을 클릭해 시점을 조작하세요</div>
  <div style="position:absolute;left:18px;bottom:16px;padding:9px 12px;background:#080c13c9;border:1px solid #ffffff1c;border-radius:6px;font:11px monospace;color:#aeb9c9">WASD MOVE　 SHIFT RUN　 E INTERACT　 F FLASHLIGHT</div>
  <div id="ls-start" style="pointer-events:auto;position:absolute;inset:0;display:flex;align-items:center;justify-content:center;text-align:center;background:radial-gradient(ellipse,#101722eF,#020408f7)">
   <div style="width:min(560px,90%);padding:28px">
    <div style="font:11px monospace;letter-spacing:5px;color:#c5a66a">A FIRST-PERSON HORROR EXPERIENCE</div>
    <div style="font:900 clamp(34px,7vw,62px) Orbitron,Arial;letter-spacing:5px;margin:17px 0 10px;text-shadow:0 0 28px #b38b4c44">LAST SCHOOL</div>
    <div style="font:13px monospace;color:#9da8b8;letter-spacing:2px">THE FINAL BELL HAS ALREADY RUNG.</div>
    <p style="color:#c2c9d3;line-height:1.9;font-size:14px;margin:24px auto">야간 자율학습이 끝난 뒤, 학교에 홀로 남았다.<br>정문은 잠겨 있고 복도 끝에서 발소리가 들린다.<br><b style="color:#d9bd82">열쇠 3개를 찾아 정문으로 탈출하라.</b></p>
    <button id="ls-begin" style="background:#a18148;border:1px solid #d0b47d;color:#fff;padding:13px 32px;font-weight:bold;letter-spacing:3px;border-radius:3px;cursor:pointer">ENTER THE SCHOOL</button>
    <div style="font:11px monospace;color:#748092;margin-top:18px">WASD · MOUSE · SHIFT · E · F</div>
   </div>
  </div>
  <div id="ls-end" style="display:none;pointer-events:auto;position:absolute;inset:0;align-items:center;justify-content:center;text-align:center;background:#020408ed">
   <div><div id="ls-end-title" style="font:900 clamp(34px,6vw,56px) Orbitron;letter-spacing:4px">ESCAPED</div><p id="ls-end-copy" style="color:#b7c1cf;margin:18px">학교를 빠져나왔다.</p><button onclick="location.reload()" style="background:#a18148;border:1px solid #d0b47d;color:white;padding:12px 25px;cursor:pointer;letter-spacing:2px">PLAY AGAIN</button></div>
  </div>
 </div>
</div>
<script src="https://cdnjs.cloudflare.com/ajax/libs/three.js/r160/three.min.js"></script>
<script>
(()=>{
const root=document.getElementById('ls-root'),canvas=document.getElementById('ls-canvas');
if(!window.THREE){document.getElementById('ls-prompt').textContent='3D 엔진을 불러오지 못했습니다. 인터넷 연결을 확인한 뒤 새로고침하세요.';return;}
const scene=new THREE.Scene();scene.background=new THREE.Color(0x070a10);scene.fog=new THREE.FogExp2(0x070a10,.027);
const camera=new THREE.PerspectiveCamera(76,root.clientWidth/root.clientHeight,.08,100);camera.rotation.order='YXZ';camera.position.set(0,1.68,13);
const renderer=new THREE.WebGLRenderer({canvas,antialias:true,powerPreference:'high-performance'});renderer.setPixelRatio(Math.min(devicePixelRatio,1.7));renderer.setSize(root.clientWidth,root.clientHeight);renderer.shadowMap.enabled=true;renderer.shadowMap.type=THREE.PCFSoftShadowMap;renderer.outputColorSpace=THREE.SRGBColorSpace;renderer.toneMapping=THREE.ACESFilmicToneMapping;renderer.toneMappingExposure=1.08;
scene.add(new THREE.HemisphereLight(0x9aa9c2,0x15131a,.35));
const fill=new THREE.AmbientLight(0x333b4c,.23);scene.add(fill);
const mats={
 concrete:new THREE.MeshStandardMaterial({color:0x333943,roughness:.94}),
 floor:new THREE.MeshStandardMaterial({color:0x252a31,roughness:.84}),
 tile:new THREE.MeshStandardMaterial({color:0x30343a,roughness:.8}),
 ceiling:new THREE.MeshStandardMaterial({color:0x171c24,roughness:1}),
 wood:new THREE.MeshStandardMaterial({color:0x493c32,roughness:.86}),
 metal:new THREE.MeshStandardMaterial({color:0x343c47,metalness:.52,roughness:.56}),
 black:new THREE.MeshStandardMaterial({color:0x090c12,roughness:.9}),
 chalk:new THREE.MeshStandardMaterial({color:0x17221f,roughness:1}),
 paper:new THREE.MeshStandardMaterial({color:0xb5ad91,roughness:1}),
 gold:new THREE.MeshStandardMaterial({color:0xd9ad52,metalness:.72,roughness:.26,emissive:0x4b2c08}),
 ghostSkin:new THREE.MeshStandardMaterial({color:0xc5c7c5,roughness:.55,emissive:0x17191b}),
 hair:new THREE.MeshStandardMaterial({color:0x08090d,roughness:.98}),
 eye:new THREE.MeshBasicMaterial({color:0x09090b})
};
const colliders=[];
function cube(x,y,z,w,h,d,mat,collide=true){const m=new THREE.Mesh(new THREE.BoxGeometry(w,h,d),mat);m.position.set(x,y,z);m.castShadow=true;m.receiveShadow=true;scene.add(m);if(collide)colliders.push({x,z,w,d});return m;}
function wall(x,z,w,d,h=3.6){return cube(x,h/2,z,w,h,d,mats.concrete,true);}
function pointLight(x,y,z,color,intensity=1,dist=9){const l=new THREE.PointLight(color,intensity,dist,2);l.position.set(x,y,z);scene.add(l);return l;}
// Building shell and long central corridor
cube(0,-.18,0,34,.36,42,mats.floor,false);cube(0,3.75,0,34,.25,42,mats.ceiling,false);
wall(-17,0,.5,42);wall(17,0,.5,42);wall(0,-21,34,.5);wall(-12,21,10,.5);wall(12,21,10,.5);
// Hall corridor sides; classroom door gaps are intentionally left open.
wall(-4.2,-13, .35,16);wall(-4.2,9,.35,16);
wall(4.2,-13,.35,16);wall(4.2,9,.35,16);
wall(-10,-4,12,.35);wall(10,-4,12,.35);
wall(-10,7,12,.35);wall(10,7,12,.35);
// Room dividers create multiple connected rooms.
wall(-10,-14,12,.28);wall(10,-14,12,.28);
wall(-10,14,12,.28);wall(10,14,12,.28);
// Exit doors at far end
const gate=cube(0,1.65,-20.55,3.4,3.3,.28,mats.metal,false);
const gateLamp=pointLight(0,2.7,-18.7,0xa52c2c,.9,7);
// Wall trim and corridor floor strips
for(let z=-18;z<=18;z+=2){cube(0,.012,z,7.8,.025,.035,mats.metal,false);}
for(const x of [-3.96,3.96])cube(x,.22,0,.07,.16,41,mats.wood,false);
// lockers along corridor
for(let side of [-1,1])for(let z=-16;z<=16;z+=2.25){
 const x=side*3.72;
 cube(x,1.25,z,.34,2.45,1.72,mats.metal,true);
 cube(x-side*.18,1.25,z,.025,2.25,1.52,new THREE.MeshStandardMaterial({color:0x222a34,metalness:.4,roughness:.55}),false);
 for(let k=0;k<4;k++)cube(x-side*.2,1.1+k*.12,z+.52,.015,.035,.025,mats.black,false);
}
// classroom furniture and recognizable props
function desk(x,z){cube(x,.72,z,1.2,.12,.72,mats.wood,false);for(const dx of [-.48,.48])for(const dz of [-.27,.27])cube(x+dx,.36,z+dz,.07,.7,.07,mats.metal,false);cube(x,.34,z+.55,.9,.08,.07,mats.wood,false);}
for(const roomX of [-10,10])for(const roomZ of [-12,10]){
 for(let r=0;r<3;r++)for(let c=0;c<3;c++)desk(roomX-1.5+c*1.5,roomZ-1.5+r*1.7);
 const board=cube(roomX,2.25,roomZ-3.7,4.5,1.25,.12,mats.chalk,false);
 cube(roomX,1.58,roomZ-3.61,4.6,.08,.2,mats.wood,false);
 // teacher desk
 cube(roomX, .72,roomZ-2.65,1.8,.16,.85,mats.wood,false);
}
// ceiling lamps, some flicker
const lamps=[];
for(let z=-18;z<=18;z+=5){
 cube(0,3.57,z,1.25,.08,.38,mats.metal,false);
 const l=pointLight(0,3.25,z,0xc5d6e8,.72,10);lamps.push({l,base:.72,phase:Math.random()*10});
}
for(const [x,z] of [[-10,-12],[10,-12],[-10,10],[10,10]])pointLight(x,3,z,0x9bacc4,.34,7);
// Scattered notice boards, posters and a clock
cube(0,2.6,-19.68,2.1,1.2,.09,mats.wood,false);cube(0,2.6,-19.61,1.9,1,.04,mats.black,false);
const clock=new THREE.Group();const face=new THREE.Mesh(new THREE.CircleGeometry(.38,32),new THREE.MeshStandardMaterial({color:0xd4d0bf}));face.position.set(3.75,2.9,-17.5);face.rotation.y=-Math.PI/2;clock.add(face);scene.add(clock);
for(const [x,z] of [[-3.95,-8],[3.95,4],[-3.95,12],[3.95,-14]]){cube(x,2.15,z,.05,1.1,1.8,mats.wood,false);cube(x*1.002,2.15,z,.025,.94,1.62,mats.paper,false);}
// Key items: one in each classroom wing
const keySpots=[[-10,0,-12],[10,0,-12],[-10,0,10]],keys=[];
keySpots.forEach((p,i)=>{const g=new THREE.Group();const ring=new THREE.Mesh(new THREE.TorusGeometry(.19,.045,10,24),mats.gold);ring.rotation.x=Math.PI/2;g.add(ring);const stem=cube(0,0,0,.09,.42,.09,mats.gold,false);stem.position.y=-.23;g.add(stem);g.position.set(p[0],p[1],p[2]);scene.add(g);const glow=pointLight(p[0],1,p[2],0xe6b95e,.55,3.5);keys.push({g,glow,got:false});});
// Hideable storage lockers: E near them hides temporarily
const hideSpots=[[-3.55,4], [3.55,-5],[-3.55,-16]];
// Ghost: non-graphic humanlike silhouette with long hair and pale face
const ghost=new THREE.Group();scene.add(ghost);ghost.visible=false;
const torso=new THREE.Mesh(new THREE.CapsuleGeometry(.34,.9,6,12),mats.ghostSkin);torso.position.y=1.05;ghost.add(torso);
const head=new THREE.Mesh(new THREE.SphereGeometry(.29,18,14),mats.ghostSkin);head.position.y=1.82;ghost.add(head);
const hairCap=new THREE.Mesh(new THREE.SphereGeometry(.34,16,12),mats.hair);hairCap.scale.set(1.05,1.2,1.05);hairCap.position.set(0,1.98,.04);ghost.add(hairCap);
for(const sx of [-.22,.22]){const strand=new THREE.Mesh(new THREE.CylinderGeometry(.045,.065,1.35,8),mats.hair);strand.position.set(sx,1.35,.12);strand.rotation.z=sx*.22;ghost.add(strand);}
for(const sx of [-.105,.105]){const e=new THREE.Mesh(new THREE.SphereGeometry(.035,8,8),mats.eye);e.position.set(sx,1.84,-.265);ghost.add(e);}
for(const sx of [-.19,.19]){const arm=new THREE.Mesh(new THREE.CapsuleGeometry(.09,.82,4,8),mats.ghostSkin);arm.position.set(sx,.88,0);arm.rotation.z=sx*1.4;ghost.add(arm);}
ghost.position.set(0,0,-17);
const flashlight=new THREE.SpotLight(0xe1eaff,3.0,25,Math.PI/7,.48,1.15);camera.add(flashlight);flashlight.position.set(0,0,0);flashlight.target.position.set(0,0,-1);camera.add(flashlight.target);scene.add(camera);
let yaw=0,pitch=0,started=false,locked=false,flashOn=true,got=0,dead=false,escaped=false,hidden=false,hideTime=0,ghostAwake=false,noise=0,elapsed=0;
const down={};let last=performance.now(),audio=null;
const $=id=>document.getElementById(id);
function beep(f=220,d=.12,type='sine',v=.025){try{if(!audio)audio=new(window.AudioContext||window.webkitAudioContext)();if(audio.state==='suspended')audio.resume();const o=audio.createOscillator(),g=audio.createGain();o.type=type;o.frequency.value=f;g.gain.value=v;o.connect(g);g.connect(audio.destination);o.start();g.gain.exponentialRampToValueAtTime(.0001,audio.currentTime+d);o.stop(audio.currentTime+d);}catch(e){}}
function message(t){$('ls-prompt').textContent=t;}
function hud(){ $('ls-keys').textContent='KEYS  [ '+got+' / 3 ]';$('ls-objective').textContent=got===3?'정문으로 돌아가 E를 누르세요':'교실을 수색해 열쇠를 찾으세요';}
function finish(win){dead=!win;escaped=win;document.exitPointerLock?.();$('ls-end').style.display='flex';$('ls-end-title').textContent=win?'YOU ESCAPED':'IT FOUND YOU';$('ls-end-copy').textContent=win?'새벽 공기가 얼굴에 닿았다. 너는 마지막 등교에서 살아남았다.':'복도에 다시 정적이 찾아왔다.';beep(win?480:65,.75,'sawtooth',.045);}
function begin(){started=true;$('ls-start').style.display='none';canvas.requestPointerLock?.();ghost.visible=true;ghostAwake=true;message('복도를 따라 교실을 수색하라. 무언가가 깨어났다.');beep(260,.18);}
$('ls-begin').addEventListener('click',begin);
document.addEventListener('pointerlockchange',()=>{locked=document.pointerLockElement===canvas;if(started&&!locked&&!dead&&!escaped)message('화면을 클릭하면 마우스 시점 조작을 다시 시작합니다.');});
canvas.addEventListener('click',()=>{if(started&&!dead&&!escaped&&!locked)canvas.requestPointerLock?.();});
document.addEventListener('mousemove',e=>{if(!locked||hidden)return;yaw-=e.movementX*.0021;pitch-=e.movementY*.0018;pitch=Math.max(-1.25,Math.min(1.25,pitch));camera.rotation.y=yaw;camera.rotation.x=pitch;});
document.addEventListener('keydown',e=>{down[e.code]=true;if(['Space','ArrowUp','ArrowDown','ArrowLeft','ArrowRight'].includes(e.code))e.preventDefault();if(e.code==='KeyF'&&started){flashOn=!flashOn;flashlight.intensity=flashOn?3:0;message(flashOn?'손전등을 켰다.':'손전등을 껐다.');beep(flashOn?400:180,.06);}if(e.code==='KeyE'&&started)interact();});
document.addEventListener('keyup',e=>down[e.code]=false);
function blocked(x,z){for(const o of colliders){if(Math.abs(x-o.x)<o.w/2+.32&&Math.abs(z-o.z)<o.d/2+.32)return true;}return false;}
function interact(){
 if(dead||escaped)return;
 const p=camera.position;
 if(Math.hypot(p.x,p.z+20)<3.3){if(got===3)finish(true);else message('정문이 잠겨 있다. 열쇠가 '+(3-got)+'개 더 필요하다.');return;}
 if(hidden){hidden=false;hideTime=0;message('숨은 곳에서 나왔다.');return;}
 let near=hideSpots.some(s=>Math.hypot(p.x-s[0],p.z-s[1])<1.6);
 if(near){hidden=true;hideTime=5.5;message('사물함 뒤에 숨었다. 잠시 움직이지 마라. E를 눌러 나오기.');return;}
 message('가까이 조사할 수 있는 물건이 없다.');
}
function update(dt){
 if(!started||dead||escaped)return;elapsed+=dt;
 const running=!!(down.ShiftLeft||down.ShiftRight),speed=running?5.3:3.15;
 let f=(down.KeyW?1:0)-(down.KeyS?1:0),s=(down.KeyD?1:0)-(down.KeyA?1:0);
 if(!hidden&&(f||s)){const len=Math.hypot(f,s);f/=len;s/=len;const dx=(-Math.sin(yaw)*f+Math.cos(yaw)*s)*speed*dt,dz=(-Math.cos(yaw)*f-Math.sin(yaw)*s)*speed*dt;let nx=camera.position.x+dx,nz=camera.position.z+dz;if(!blocked(nx,camera.position.z))camera.position.x=nx;if(!blocked(camera.position.x,nz))camera.position.z=nz;noise=running?1:.4;}else noise=0;
 if(hidden){hideTime-=dt;if(hideTime<=0){hidden=false;message('숨을 곳에서 나왔다.');}}
 camera.position.y=1.68+(!hidden&&(f||s)?Math.sin(elapsed*13)*.025:0);
 // Floating collectible keys
 for(const k of keys)if(!k.got){k.g.rotation.y+=dt*1.1;k.g.position.y=.95+Math.sin(elapsed*2+k.g.position.x)*.13;if(Math.hypot(camera.position.x-k.g.position.x,camera.position.z-k.g.position.z)<1.25){k.got=true;k.g.visible=false;k.glow.visible=false;got++;hud();message('열쇠를 획득했다. 금속 소리가 복도에 울렸다.');beep(690,.22,'triangle',.045);}}
 // Fluorescent light flicker
 lamps.forEach((a,i)=>{const flick=(Math.random()<.018)?Math.random()*.12:1;a.l.intensity=a.base*flick*(.9+.1*Math.sin(elapsed*3+i));});
 // Ghost stalking and pursuit. It becomes faster as keys are collected.
 const dx=camera.position.x-ghost.position.x,dz=camera.position.z-ghost.position.z,dist=Math.hypot(dx,dz);
 const sees=dist<14 && !hidden;
 if(sees){const sp=(got?1.45+got*.28:1.05)+(noise*.55)+(dist<5?.55:0);ghost.position.x+=dx/(dist||1)*sp*dt;ghost.position.z+=dz/(dist||1)*sp*dt;ghost.lookAt(camera.position.x,1,camera.position.z);}
 else if(!hidden){ghost.position.x=Math.sin(elapsed*.19)*2.6;ghost.position.z=-16+Math.sin(elapsed*.23)*1.4;}
 ghost.position.y=Math.sin(elapsed*2.1)*.055;
 const threat=dist<4?'CRITICAL // RUN':dist<8?'DETECTED // NEAR':dist<13?'SIGNAL // MOVING':'LOW // QUIET';
 $('ls-threat').textContent=hidden?'HIDDEN // HOLD':threat;$('ls-threat').style.color=dist<5?'#ff6565':dist<10?'#e2b46a':'#9fb4a3';
 gateLamp.intensity=got===3?1.8:.45;
 if(!hidden&&dist<1.12)finish(false);
 if(dist<8&&Math.random()<.006)beep(80+Math.random()*35,.18,'sawtooth',.009);
}
function animate(now){requestAnimationFrame(animate);const dt=Math.min((now-last)/1000,.04);last=now;update(dt);renderer.render(scene,camera);}
requestAnimationFrame(animate);
new ResizeObserver(()=>{const w=root.clientWidth,h=root.clientHeight;camera.aspect=w/h;camera.updateProjectionMatrix();renderer.setSize(w,h);}).observe(root);
hud();
})();
</script>
"""
components.html(GAME, height=840, scrolling=False)
st.markdown("""
<div style="display:flex;gap:18px;flex-wrap:wrap;color:#929cab;font:11px monospace;margin-top:8px">
<span>WASD 이동</span><span>마우스 시점</span><span>SHIFT 달리기</span><span>E 조사 / 숨기</span><span>F 손전등</span>
</div>
""", unsafe_allow_html=True)
st.caption("권장 환경: 데스크톱 Chrome 또는 Edge · 안정적인 3D 렌더링을 위해 하드웨어 가속과 인터넷 연결이 필요합니다.")
