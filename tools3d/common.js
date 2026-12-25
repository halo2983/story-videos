import {THREE,M,E,mesh,rb,taper,dude,halo,lines,rnd,rs,metal,gold,town,room,home,tower,clockFace,confetti,poof,wallLamp,words,wood,env,F3,spoon,giantHead,sleeper,bed,tuck,sleepy,zzz,zlive,drum,pillow,rings,tree} from './lib5.js';
export const HERO={hair:'#ff7a2e',eye:'#2a7ad0',top:'#2a6ae0',stripe:'#ffffff',collar:'#ffd24a',legs:'#3a3f68',cuff:'#1c3f9a',seed:4,kind:'smug',hs:{seed:18,flick:.4,mess:1.35,front:.3}};
export const SIS={hair:'#ff7a2e',eye:'#2a9a6a',top:'#ff6aa0',stripe:'#fff0f6',collar:'#ffffff',legs:'#7a4ac0',cuff:'#d83a7a',seed:12,kind:'calm',hs:{seed:9,drop:.7,mess:.6,flick:.12,front:.28,side:-.5}};
export const MUM={hair:'#d85a1e',eye:'#3a8a5a',top:'#2fa38a',stripe:'#fff6e0',collar:'#ffe08a',legs:'#5a4a78',seed:8,kind:'flat',hs:{seed:27,drop:.35,mess:.5,front:.3}};
export const LADY={hair:'#e4e0f0',eye:'#6a4ab0',top:'#8a4ac0',stripe:'#f4e0ff',collar:'#ffd0e8',legs:'#4a3a68',seed:6,kind:'flat',hs:{seed:41,mess:.7,flick:.3,front:.36,vol:2.3}};
export const TEA={hair:'#4a2f2a',eye:'#5a3420',top:'#c0392e',stripe:'#ffe9c8',collar:'#fff',legs:'#3a3a48',seed:3,kind:'hero',skin:'#c98a5e',hs:{seed:33,mess:.4,flick:.1,front:.4}};
export const V1={hair:'#2a2a3a',eye:'#5a3420',top:'#ffb02e',stripe:'#fff',collar:'#e8455f',legs:'#4a5068',seed:9,kind:'flat',skin:'#8d5a3c',hs:{seed:22}},V2={hair:'#e8d08a',eye:'#3a7ad0',top:'#3aa878',stripe:'#e8ffe8',collar:'#fff',legs:'#5a4a40',seed:15,kind:'flat',hs:{seed:5}},V3={hair:'#6a3a2a',eye:'#5a3420',top:'#e8604a',stripe:'#ffe',collar:'#ffd24a',legs:'#3f5478',seed:19,kind:'flat',skin:'#e8a878',hs:{seed:51,front:.4}};
export const put=(sc,o,x=0,y=0,z=0,ry=0,s=1)=>{const p=dude(o);p.position.set(x,y,z);p.rotation.y=ry;p.scale.setScalar(s);sc.add(p);return p};
export const L=(a,b,e)=>a+(b-a)*e,cl=u=>Math.max(0,Math.min(1,u)),ss=u=>{u=cl(u);return u*u*(3-2*u)},back=u=>{u=cl(u);const c=1.7;return 1+(c+1)*(u-1)**3+c*(u-1)**2},out=u=>1-(1-cl(u))**3;
// camera around a point: w = width of the frame in units, yaw/pitch/roll in radians, all [from,to]
export const shot=(c,o={})=>{const O={p:[0,4.45,0],w:[3.6,3.1],yaw:[0,0],pitch:[.0,.0],roll:[0,0],at:.42,fov:40,ease:u=>.5*u+.5*ss(u),...o},P=O.p,Q=O.q||P;return(u,t=0)=>{const e=O.ease(u),w=L(O.w[0],O.w[1],e)*(O.k??1.25)+(O.k?0:1.1),H=w*16/9,d=Math.min(17,H/2/Math.tan(O.fov*Math.PI/360)),y=L(...O.yaw,e),q=L(...O.pitch,e),T=new THREE.Vector3(L(P[0],Q[0],e),L(P[1],Q[1],e),L(P[2],Q[2],e));c.fov=Math.atan(H/2/d)*360/Math.PI;c.near=.2;c.up.set(0,1,0);const dir=new THREE.Vector3(Math.sin(y)*Math.cos(q),Math.sin(q),Math.cos(y)*Math.cos(q));const up=new THREE.Vector3(0,1,0).addScaledVector(dir,-dir.y).normalize();const m=T.clone().addScaledVector(up,-(.5-O.at)*H);c.position.copy(m).addScaledVector(dir,d);c.position.y=Math.max(.25,c.position.y);c.lookAt(m);c.rotateZ(L(...O.roll,e)+Math.sin(t*1.7)*.004);c.position.x+=Math.sin(t*1.1)*.02;c.position.y+=Math.sin(t*1.5)*.015}};
export const hold=(p,i,o,x=0)=>{o.position.set(0,-.12,.18);o.rotation.set(Math.PI/2+x,0,0);p.arms[i].hand.add(o);p.fist(i);p.item={i,o,lean:x,side:0};return o};
export const sparks=(sc,col,n,p,R,v=1)=>{const m=E(col,1.7);rs(n);const a=[...Array(n)].map(()=>[mesh(new THREE.OctahedronGeometry(rnd(.04,.12)),m,0,0,0,sc),new THREE.Vector3(rnd(-1,1),rnd(-.5,1),rnd(-1,1)).normalize().multiplyScalar(rnd(.3,1)*R),rnd(0,6)]);a.forEach(q=>q[0].castShadow=false);return t=>{const e=1-Math.exp(-Math.max(0,t)*4*v);a.forEach(q=>{q[0].position.set(p[0]+q[1].x*e,p[1]+q[1].y*e-Math.max(0,t)**2*1.6,p[2]+q[1].z*e);q[0].rotation.set(t*5,q[2],0);q[0].scale.setScalar(t<=0?.001:Math.max(.001,1.3-t*.8))})}};

// time inside a shot when a word starts (or ends)
export const at=(i,w,e=1,n=0)=>{const F=TM.frames,q=TM.words.filter(x=>x[1]>=F[i]/30-.02&&x[1]<F[i+1]/30&&x[0].toLowerCase().startsWith(w));return q[n][e]-F[i]/30};
export const specs=p=>{const m=M('#241418',{roughness:.3});for(const k of[-1,1]){const t=mesh(new THREE.TorusGeometry(.27,.045,10,28),m,k*.29,.06,.72,p.head)}rb(.14,.06,.06,.02,m,0,.08,.74,p.head);return p};
export const bun=(p,c)=>{mesh(new THREE.SphereGeometry(.42,20,14),M(c,{roughness:.6}),0,1.02,-.1,p.head);return p};
export const table=(sc,w=9,z=1.6,y=2.5)=>{rb(w,.3,2.8,.1,wood('#c9824a',3,.7),0,y,z,sc);rb(w-.8,.06,1.5,.02,M('#ffffff',{roughness:.8}),0,y+.17,z,sc);for(const k of[-1,1])rb(.4,y,.4,.1,M('#8a4f2c'),k*(w/2-.5),y/2,z+.8,sc)};
export const party=p=>{const g=new THREE.Group();mesh(new THREE.ConeGeometry(.5,1.15,24),M('#ffd24a',{roughness:.5}),0,.5,0,g);mesh(new THREE.SphereGeometry(.17,12,10),M('#ff4a6a'),0,1.1,0,g);for(let i=0;i<5;i++)mesh(new THREE.SphereGeometry(.09,10,8),M(['#ff4a6a','#4ab8ff','#fff'][i%3]),Math.sin(i*1.3-1.2)*.34,.15+i*.12,Math.cos(i*1.3-1.2)*(.36-i*.03),g);g.position.set(.1,.86,.0);g.rotation.z=-.12;p.head.add(g);return p};
export const sheetT=(f,w=512,h=640)=>{const c=document.createElement('canvas');c.width=w;c.height=h;f(c.getContext('2d'));const t=new THREE.CanvasTexture(c);t.colorSpace=THREE.SRGBColorSpace;return t};

export const GRAN={hair:'#f1ecff',eye:'#6a4ab0',top:'#e0609a',stripe:'#fff0f6',collar:'#ffffff',legs:'#7a5aa8',cuff:'#b83a78',seed:6,kind:'calm',hs:{seed:41,mess:.5,flick:.22,front:.4,vol:2.2}};
export const KID={hair:'#3a2a5a',eye:'#2a9ad0',top:'#ffb02e',stripe:'#ffffff',collar:'#2fa3b8',legs:'#34508a',cuff:'#e0762a',seed:4,kind:'calm',hs:{seed:18,flick:.4,mess:1.3,front:.3}};
export const MAY={hair:'#5a3a2a',eye:'#3a6ad0',top:'#26305c',stripe:'#e8304a',collar:'#ffd24a',legs:'#26305c',seed:10,kind:'hero',skin:'#f0b48a',hs:{seed:29,front:.4,mess:.5}};
export const topHat=p=>{const m=M('#1a1a2e',{roughness:.4}),g=new THREE.Group();mesh(new THREE.CylinderGeometry(.98,.98,.1,32),m,0,0,0,g);mesh(new THREE.CylinderGeometry(.64,.6,1.15,32),m,0,.58,0,g);mesh(new THREE.CylinderGeometry(.65,.65,.2,32),M('#e8304a'),0,.18,0,g);g.position.set(0,.86,-.03);p.head.add(g);p.hat=g;return p};
export const tache=p=>{const st=M('#5a3a2a',{roughness:.8});for(const k of[-1,1]){const q=mesh(new THREE.SphereGeometry(.2,16,12),st,k*.2,-.2,.68,p.head);q.scale.set(1.35,.5,.45);q.rotation.z=-k*.3}return p};
export const gran=(sc,...a)=>specs(bun(put(sc,GRAN,...a),'#f1ecff'));
export const cast=[KID,V1,V2,V3,LADY,TEA];
// the move: one finger on the lips, leaning in
export const SH=[-1.351,-.749,-1.536,-.59];
export const finger=p=>{const f=rb(.24,.66,.24,.11,M(p.sk||'#ffcfa6',{roughness:.5}),-.1,-.52,.02,p.arms[1].hand);p.fg1=f;p.fist(1);f.visible=false;return p};
export const shush=(p,q)=>{const a=[-.1,.12,-.2,0],b=SH.map((v,i)=>L(a[i],v,q));p.set([.1,.16,-.35],b);p.fg1.visible=q>.3;p.torso.rotation.x=.16*q;p.head.position.z=.12*q};
export const mk=(sc,o,...a)=>{const p=put(sc,o,...a);p.sk=o.skin;return finger(p)};
export const big=(sc,x=0,y=15,z=-44,s=1.1)=>{const h=giantHead();h.position.set(x,y,z);h.scale.setScalar(s);sc.add(h);return h};
export const sneak=(p,t,ph=0)=>{const a=Math.sin(t*5.5+ph);p.leg([-.35-a*.75,.04,Math.max(.1,.5+a*.9)],[-.35+a*.75,.04,Math.max(.1,.5-a*.9)]);p.set([-1.9+a*.2,.25,-1.0],[-1.9-a*.2,.25,-1.0]);p.torso.rotation.x=.28;p.position.y=Math.abs(Math.cos(t*5.5+ph))*.22};
export const run=(p,t,sp=17)=>{const a=Math.sin(t*sp);p.leg([a*1.1,.05,Math.max(.15,-a*1.6)],[-a*1.1,.05,Math.max(.15,a*1.6)]);p.set([-a*1.2,.2,-1.5],[a*1.2,.2,-1.5]);p.torso.rotation.x=.3;p.position.y=Math.abs(Math.cos(t*sp))*.3};

export * from './lib5.js';
