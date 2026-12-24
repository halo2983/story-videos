import {THREE,M,E,mesh,box,person,world,town,house,castle,embers,stall,room,harbour,banner,rnd,rs,cloth,taper} from './lib.js';
const BOY={coat:'#2f6fb0',trim:'#e6d3a0',hair:'#7a4526',style:'spiky',eye:'#3f9a5a',legs:'#3a3040',plain:1,seed:1};
const MUM={coat:'#b84a38',trim:'#e8c060',hair:'#8a4522',style:'long',eye:'#3f9a5a',apron:1,plain:1,seed:2};
const GRAN={coat:'#5a4a94',trim:'#cfc8e8',hair:'#dcd6e2',style:'long',eye:'#3f9a5a',cloak:'#46407a',plain:1,seed:3,old:1,gem:'#7af0b0'};
const KING={coat:'#6a1fa0',trim:'#ffc62e',hair:'#d9763a',style:'long',crown:1,beard:'#d9763a',cape:'#c0203f',eye:'#c98a1e',kind:'angry',seed:4};
const V=[{coat:'#2a8a62',hair:'#3a2018',style:'short',skin:'#b97a52'},{coat:'#d0672e',hair:'#ffb04a',style:'long',eye:'#3f7c9a'},{coat:'#4a5fc0',hair:'#1f1f30',style:'spiky'},{coat:'#b8407e',hair:'#f08ac0',style:'long',eye:'#a0327a'},{coat:'#9a7a2a',hair:'#5a3a22',style:'short',beard:'#5a3a22'},{coat:'#3f94a0',hair:'#4ab890',style:'spiky',skin:'#8d5a3c'},{coat:'#7a4a9a',hair:'#e8e0d0',style:'short'},{coat:'#c83a48',hair:'#6b3a1e',style:'long',skin:'#d9a27c'}].map((o,i)=>({plain:1,trim:'#e0c48a',seed:i+5,kind:i%3==1?'happy':'calm',...o}));
const put=(sc,o,x,y,z,ry=0,s=1)=>{const p=person(o);p.position.set(x,y,z);p.rotation.y=ry;p.scale.setScalar(s);sc.add(p);return p};
const L=(a,b,e)=>a+(b-a)*e,ss=u=>u*u*(3-2*u);
// slow, even camera glide with gentle ends
const cam=(c,a,b,l,m,f=42,g=f)=>u=>{const e=.45*u+.55*ss(u);c.fov=L(f,g,e);c.position.set(L(a[0],b[0],e),L(a[1],b[1],e),L(a[2],b[2],e));c.lookAt(L(l[0],m[0],e),L(l[1],m[1],e),L(l[2],m[2],e))};
const go=(p,t,sp=1)=>{const a=Math.sin(t*6.2*sp)*.46;p.legs[0].rotation.x=a;p.legs[1].rotation.x=-a;p.skirt[0].rotation.x=a*.55;p.skirt[1].rotation.x=-a*.55;p.arms[0].rotation.x=-a*.7;p.arms[1].rotation.x=a*.7;return Math.abs(Math.cos(t*6.2*sp))*.09};
const chat=(p,t,k=0)=>{p.live(t,Math.sin(t*1.1+k*2)>-.5);p.arms[k%2].rotation.x=-.75-Math.sin(t*3+k)*.35;p.arms[k%2].rotation.z=(k%2?1:-1)*.25};
const pairs=(sc,L)=>{const P=[];L.forEach(([x,z,a,b,ry=0],i)=>{const g=new THREE.Group();g.position.set(x,0,z);g.rotation.y=ry;sc.add(g);for(const[s,v]of[[-1,a],[1,b]]){const p=person(V[v]);p.position.x=s*1.9;p.rotation.y=-s*1.05;g.add(p);P.push(p)}});return t=>P.forEach((p,i)=>chat(p,t+i*.7,i))};
const market=sc=>{stall(sc,-7.2,-3,'#c8402f',.75);stall(sc,7.4,-5,'#2f62b8',-.75);stall(sc,-7.8,-11,'#2f8a5a',.8);stall(sc,8,-13,'#d99a2a',-.8)};
export const S=[
// 0 everyone's mouths move
(sc,c)=>{world(sc,'day',{sh:22});town(sc,{w:12.5});market(sc);const pp=pairs(sc,[[-5,2.2,0,1,.2],[5.3,1,2,3,-.2],[-4.4,-7,4,5,.3],[4.6,-9,6,7]]);const b=put(sc,BOY,0,0,-6,0,.9);const k=cam(c,[0,9.5,21],[0,5.4,10.5],[0,5,-8],[0,4.2,-2],46,42);return(t,u)=>{pp(t);b.position.z=-6+t*1.5;b.live(t,0,Math.sin(t*1.2)*.4);b.position.y=go(b,t);k(u)}},
// 1 home
(sc,c)=>{const f=room(sc);const b=put(sc,BOY,-1.7,.1,-.6,.25,.9),m=put(sc,{...MUM,kind:'angry'},2.3,0,-.9,-.7);const k=cam(c,[-1.6,5.6,12.5],[.9,5.3,10.2],[0,3.9,0],[.5,4.2,0],42);return(t,u)=>{f(t);const q=talk('mum');b.live(t,0,q?.45:.1,q?.08:0);m.live(t,q,-.12);m.arms[0].rotation.set(q?-1.35-Math.sin(t*9)*.16:-.35,0,-.2);m.arms[1].rotation.set(-.2,0,.55);k(u)}},
// 2 silent market, tracking
(sc,c)=>{world(sc,'day',{sh:22});town(sc,{w:12.5});market(sc);const pp=pairs(sc,[[-5.4,-1.5,1,6],[-1.2,-4,2,7],[4.4,-2,0,3],[9.4,-3,5,4]]);const b=put(sc,BOY,-3.4,0,3.4,Math.PI/2-.35,.9);const k=cam(c,[-4.6,4.4,14.5],[2.6,4.4,13.8],[-3,3.6,0],[2.6,3.7,0],42);return(t,u)=>{pp(t);b.position.x=-3.6+t*1.75;b.live(t,0,-.35);b.position.y=go(b,t);k(u)}},
// 3 his face, mouths behind
(sc,c)=>{world(sc,'day');town(sc,{w:12.5});market(sc);const pp=pairs(sc,[[-3.6,-4.2,3,0],[3.5,-4.8,5,1],[0,-9,4,2]]);const b=put(sc,{...BOY,kind:'flat'},0,0,0,0,.9);const k=cam(c,[-1.9,4.8,8.6],[1,4.7,6.9],[0,4.25,0],[0,4.35,0],40);return(t,u)=>{pp(t);b.live(t,0,L(.4,-.35,ss(u)));k(u)}},
// 4 the king's speech
(sc,c)=>{world(sc,'day',{sh:22});castle(sc,0,-26,1.1);banner(sc,-6,-3,'#a3203f',9);banner(sc,4.6,-3,'#a3203f',9);const st=M('#b8a6b8');box(9,3,5,st,0,1.5,-3,sc,.1);box(9.4,.3,5.4,M('#ffc62e',{metalness:.6,roughness:.3}),0,3,-3,sc,.05);const q=put(sc,KING,0,3.1,-2.4);const C=[0,1,2,3,4,5,6].map(i=>put(sc,V[i],-6+i*2,-.6,4.6+(i%2)*1.1,Math.PI+(3-i)*.06,.9));const k=cam(c,[4.6,3.4,15.5],[-1.6,5.4,13],[0,5.6,-2],[0,7.2,-2],46,40);return(t,u)=>{q.live(t,1);q.arms[0].rotation.set(-1.7-Math.sin(t*4.1)*.7,0,-.5);q.arms[1].rotation.set(-1.9+Math.sin(t*3.3)*.8,0,.5);q.position.x=Math.sin(t*1.3)*.7;C.forEach((p,i)=>p.live(t,0,Math.sin(t*.7+i*2)*.35));k(u)}},
// 5 the stranger passes
(sc,c)=>{world(sc,'gold',{sh:20});town(sc,{w:11});const b=put(sc,{...BOY,kind:'flat'},1.7,0,-5,0,.9),g=put(sc,GRAN,-1.75,0,5.4,Math.PI);const k=cam(c,[-.2,4.9,15],[-.2,4.8,13],[-.1,4.1,0],[.1,4.2,0],42);return(t,u)=>{b.position.z=-5+t*2;b.live(t,0,0);b.position.y=go(b,t);g.position.z=5-t*3;g.live(t,0,-.2);g.position.y=go(g,t+.4,.9);k(u)}},
// 6 her line, close, face half in shadow
(sc,c)=>{world(sc,'gold',{sh:20});town(sc,{w:11});const g=put(sc,GRAN,-1,0,0,.35),b=put(sc,BOY,2.5,0,-2.6,-.15,.9);const k=cam(c,[1.5,5,8.4],[.4,5,7],[-.5,4.6,0],[-.7,4.7,0],40);return(t,u)=>{g.live(t,talk('gran'),L(.25,.05,ss(u)),.05);b.live(t,0,0);k(u)}},
// 7 he hears it
(sc,c)=>{world(sc,'gold');town(sc,{w:11});const b=put(sc,{...BOY,kind:'shock'},0,0,0,-.3,.9);const e=embers(sc,30,'#ffd98a',[7,9,5]);const k=cam(c,[2.3,4.9,7.6],[-.7,4.8,5.7],[0,4.3,0],[0,4.45,0],40);return(t,u)=>{e(t*.5);b.live(t,0,L(-.55,.35,ss(Math.min(1,u*1.5))));k(u)}},
// 8 down to the harbour
(sc,c)=>{world(sc,'gold',{sh:24,far:210,rot:1.2});const h=harbour(sc);house(sc,-11,-1,1.2,'#c9824f','#7a2338',.9);house(sc,11.5,0,1.25,'#d6a35c','#2f3d73',-.9);const g=put(sc,GRAN,.6,.1,-3,Math.PI),b=put(sc,BOY,-1,0,5,Math.PI,.9);const k=cam(c,[-3.4,8.6,19],[2.6,5.6,14.5],[0,4,-4],[0,4,-10],46);return(t,u)=>{h(t);g.position.z=-3-t*2;g.live(t,0);g.position.y=go(g,t,.85)+(g.position.z<-5?.7:.1);b.position.z=5-t*2.3;b.live(t,0);b.position.y=go(b,t);k(u)}},
// 9 his question
(sc,c)=>{world(sc,'gold',{far:210,rot:3.6});house(sc,-8,-12,1.2,'#c9824f','#7a2338',.4);house(sc,7,-13,1.25,'#d6a35c','#2f3d73',-.4);const b=put(sc,BOY,0,0,0,.2,.9);b.kind='shock';const k=cam(c,[-1.3,4.6,7.8],[-.4,4.6,6.8],[0,4.2,0],[0,4.3,0],40);return(t,u)=>{b.live(t,talk('boy'),.1);b.arms[1].rotation.x=-.5-Math.sin(t*2)*.1;k(u)}},
// 10 the hood comes down
(sc,c)=>{world(sc,'gold',{sh:20,far:210,rot:1.2});const h=harbour(sc);const g=put(sc,GRAN,0,.75,-9,Math.PI);const e=embers(sc,40,'#ffe6a8',[8,10,16]);const k=cam(c,[1.8,5.9,1.6],[-.5,5.8,-2.3],[0,5.1,-9],[0,5.35,-9],42);return(t,u)=>{h(t);e(t*.5);const q=ss(Math.min(1,Math.max(0,(t-.05)/.75)));g.rotation.y=L(Math.PI*.75,.05,q);const w=ss(Math.min(1,Math.max(0,(t-.45)/.7)));g.hood.rotation.x=-w*1.75;g.hood.position.set(0,.12-w*.72,-w*.72);g.hood.scale.setScalar(1-w*.2);if(t>1.3&&!talk('gran'))g.kind='happy';g.live(t,talk('gran'),0,.03);k(u)}},
// 11 mum runs in and stops
(sc,c)=>{world(sc,'gold',{sh:22,far:210,rot:3.6});house(sc,-9,-14,1.3,'#c9824f','#7a2338',.4);house(sc,8.5,-15,1.3,'#d6a35c','#2f3d73',-.4);const m=put(sc,{...MUM,kind:'shock'},1.2,0,-12,0),b=put(sc,BOY,-2.3,0,2.2,.5,.9);const k=cam(c,[-1,5,13.5],[.7,5,10.6],[0,4,-3],[.5,4.3,0],42);return(t,u)=>{const T=1.75,q=Math.min(1,t/T),z=L(-13,.4,1-(1-q)**1.35);m.position.z=z;m.live(t,0);if(q<1){m.position.y=go(m,t,1.9)*1.6;m.rotation.x=.1*(1-q)}else{m.position.y=0;m.rotation.x=0;m.legs.forEach(l=>l.rotation.x=0);m.skirt.forEach(l=>l.rotation.x=0);m.pose([-.25,0,.2],[-.9,0,.05])}b.live(t,0,L(0,1,ss(Math.min(1,t/1.4))));k(u)}},
// 12 one word
(sc,c)=>{world(sc,'gold',{far:210,rot:3.6});house(sc,-8,-13,1.2,'#c9824f','#7a2338',.4);house(sc,7.5,-14,1.25,'#d6a35c','#2f3d73',-.4);const m=put(sc,{...MUM,kind:'shock'},0,0,0,-.15);const e=embers(sc,24,'#ffe6a8',[6,9,5]);const k=cam(c,[.9,5.2,7.2],[.3,5.15,5.5],[0,4.65,0],[0,4.8,0],40);return(t,u)=>{e(t*.4);m.live(t,talk('mum'),.12);k(u)}},
// 13 the hug and the ship
(sc,c)=>{world(sc,'gold',{sh:22,far:210,rot:1.2});const h=harbour(sc);const g=put(sc,{...GRAN,kind:'happy'},1.15,.75,-9,-1.5),m=put(sc,{...MUM,kind:'happy'},-1.15,.75,-9,1.5),b=put(sc,{...BOY,kind:'happy'},-3.6,0,-2.4,2.6,.9);g.hood.rotation.x=-1.75;g.hood.position.set(0,-.6,-.72);g.hood.scale.setScalar(.8);const e=embers(sc,60,'#ffe6a8',[12,14,16]);const k=cam(c,[-2.4,5.4,2.6],[2.6,8,10],[0,4.8,-9],[1.6,6,-12],42,50);return(t,u)=>{h(t);e(t*.5);const q=ss(Math.min(1,t/1.1));g.position.x=L(2,.92,q);m.position.x=L(-2,-.92,q);g.live(t,0,0,.12);m.live(t,0,0,.12);for(const p of[g,m]){p.arms[0].rotation.set(-1.45*q,0,.22*q);p.arms[1].rotation.set(-1.45*q,0,-.22*q)}b.live(t,0,0);k(u)}},
// 14 louder
(sc,c)=>{const f=room(sc);const b=put(sc,{...BOY,kind:'happy',scarf:'#d63a3a'},0,.1,-.7,0,.9),m=put(sc,{...MUM},3,0,-1.6,-.6),g=put(sc,{...GRAN,cloak:0},-3,0,-1.6,.6);const k=cam(c,[0,5.4,11.5],[0,6.2,17],[0,4.3,0],[0,4,0],42);return(t,u)=>{f(t);const A=talk('gran'),B=talk('mum');b.live(t,0,A?-.5:B?.5:0);m.live(t,B||(A&&Math.sin(t*3)>0),-.1);g.live(t,A||B,.1);m.arms[0].rotation.set(B?-1.35-Math.sin(t*9)*.18:-.3,0,-.2);g.arms[1].rotation.set(A||B?-1.35-Math.sin(t*8+1)*.18:-.3,0,.2);k(u)}}
];
