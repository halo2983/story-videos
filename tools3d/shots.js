import {THREE,M,E,mesh,rb,wood,man,dog,lights,shelfWall,menuWall,counter,loaf,umbrella,busstop,rain,rnd,rs} from './lib2.js';
const HERO={hair:'#2c3a66',eye:'#3f62b0',top:'#dfe8f6',collar:1,plainTop:1,apron:'#e8965a',seed:1,kind:'flat',hs:{part:.25,front:.17,seed:4,flick:.2}};
const GIRL={hair:'#e88a5a',eye:'#2f8f7a',coat:'#ffcf3f',top:'#fff',lash:1,seed:2,kind:'calm',hs:{seed:9,front:.2,side:-.55,back:-.6,flick:.1,drop:.55,mess:.7,part:-.2}};
const GUY={beard:'#6a4028',hair:0,cap:'#4a6a8a',eye:'#5a3420',top:'#b8503e',seed:3,kind:'angry',skin:'#f3bf98'};
const X=[{hair:'#e9d9a8',top:'#8fb6e0',seed:5,hs:{seed:12}},{hair:'#5a3020',top:'#d98aa8',lash:1,seed:6,hs:{seed:14,drop:.9,mess:.6}},{hair:'#a8a4b0',top:'#6a9a78',seed:7,skin:'#c98e66',hs:{seed:17}},{hair:'#1f1a22',top:'#e0b84a',seed:8,skin:'#8d5a3c',hs:{seed:21}}];
const put=(sc,o,x,y,z,ry=0,s=1)=>{const p=man(o);p.position.set(x,y,z);p.rotation.y=ry;p.scale.setScalar(s);sc.add(p);return p};
const L=(a,b,e)=>a+(b-a)*e;
// The format: one person in the middle, eye level, head about half the frame wide, slow push in.
const shot=(c,o={})=>{const O={x:0,y:4.62,z:0,w:[3.35,2.95],yaw:0,at:.40,fov:26,h:0,...o};return u=>{const w=L(O.w[0],O.w[1],u),H=w*16/9,d=H/2/Math.tan(O.fov*Math.PI/360),cy=O.y-(.5-O.at)*H,yw=Array.isArray(O.yaw)?L(O.yaw[0],O.yaw[1],u):O.yaw;c.fov=O.fov;c.near=.5;c.position.set(O.x+Math.sin(yw)*d,cy+O.h,O.z+Math.cos(yw)*d);c.lookAt(O.x,cy,O.z)}};
const free=(c,a,b,l,m,f)=>u=>{c.fov=f;c.position.set(L(a[0],b[0],u),L(a[1],b[1],u),L(a[2],b[2],u));c.lookAt(L(l[0],m[0],u),L(l[1],m[1],u),L(l[2],m[2],u))};
const rest=p=>{p.arms[0].rotation.set(-.72,0,-.02);p.arms[1].rotation.set(-.72,0,.02)};
const heroSet=(sc,k,o={})=>{lights(sc,{bg:'#ffeee6'});shelfWall(sc,o);counter(sc);const p=put(sc,{...HERO,kind:k},0,0,0);rest(p);return p};
const custSet=(sc,o={})=>{lights(sc,{bg:'#cfe9e0',gnd:'#d8d0b8',rim:'#d8fff0'});menuWall(sc,o);counter(sc,{y:1.75,z:2.3})};
const bakery=sc=>{lights(sc,{bg:'#ffeee6',sh:13});const w=M('#ffe6dc',{roughness:.95});rb(26,14,.4,.05,w,0,7,-7,sc);rb(.4,14,30,.05,M('#cfe9e0',{roughness:.95}),-9,7,4,sc);const f=mesh(new THREE.PlaneGeometry(50,50),wood('#ecd0ac',8,8),0,0,0,sc);f.rotation.x=-Math.PI/2;
 for(const y of[5.2,7.6]){rb(11,.18,1.1,.04,wood('#d9a566',3,.3),1,y,-6.2,sc);for(let i=0;i<8;i++)loaf(-3.8+i*1.35,y+.09,-6.15,sc,['#d98f3e','#c9782c','#e3a552'][i%3],i%2)}
 rb(13,2.1,1.9,.08,wood('#f0d9bb',5,1),1.4,1.05,-1.4,sc);rb(13.4,.24,2.2,.07,wood('#e3b077',4,.6),1.4,2.2,-1.4,sc);for(let i=0;i<5;i++)loaf(4+i*.95,2.32,-1.4,sc,'#d98f3e',(i+1)%3);
 rb(4.2,4.4,.2,.05,wood('#fff',1,1),-8.8,5.6,1.5,sc).rotation.y=Math.PI/2;const g=mesh(new THREE.PlaneGeometry(3.8,4),new THREE.MeshBasicMaterial({color:'#dff4ff'}),-8.66,5.6,1.5,sc);g.rotation.y=Math.PI/2;
 const h=put(sc,HERO,1.2,0,-3.4);rest(h);const P=[put(sc,{...GUY},.9,0,1.5,Math.PI-.25),put(sc,X[1],-3.1,0,.6,2.5),put(sc,X[0],-5.6,0,.2,1),put(sc,X[2],4.4,0,2.2,-2.3),put(sc,X[3],6.5,0,.8,-.9)];const d=dog();d.position.set(-1.3,-.7,4.2);d.rotation.y=.12;d.scale.setScalar(.62);sc.add(d);return{h,P,d,live:t=>{h.live(t,0);d.live(t,0);P.forEach((p,i)=>{p.live(t,Math.sin(t*1.3+i*2)>-.6);p.arms[i%2].rotation.x=-.9-Math.sin(t*3.2+i)*.4;p.arms[1-i%2].rotation.x=-.1})}}};
const FB=(sc,o={})=>{busstop(sc);return rain(sc)};
const KID=.8,HK={...HERO,apron:0,top:'#7f96b8',plainTop:0,collar:0},GK={...GIRL,coat:0,top:'#d8c8b0'};
export const S=[
(sc,c)=>{const b=bakery(sc);const k=free(c,[7.6,10.6,18.5],[5.4,9,16.4],[.7,3.2,-.6],[.8,3.3,-.8],34);return(t,u)=>{b.live(t);k(u)}},
(sc,c)=>{const b=bakery(sc);const k=free(c,[1.2,5.2,16.4],[.2,4.6,14],[-.8,3.6,0],[-1.1,3.5,1],38);return(t,u)=>{b.live(t);k(u)}},
(sc,c)=>{lights(sc,{bg:'#d9e6ff',gnd:'#c8c0d8'});menuWall(sc,{c:'#c3d6fb',board:0});counter(sc,{y:1.6,z:2.2});const d=dog();sc.add(d);const k=shot(c,{y:4.45,w:[3.7,3.3],at:.42});return(t,u)=>{d.live(t,talk('dog'));k(u)}},
(sc,c)=>{const p=heroSet(sc,'flat');const k=shot(c,{w:[3.5,2.95]});return(t,u)=>{p.live(t,0,{look:Math.sin(t*.7)*.1});k(u)}},
(sc,c)=>{custSet(sc);const p=put(sc,GUY,0,0,0);const k=shot(c,{w:[3.4,2.95]});return(t,u)=>{p.live(t,1,{nod:Math.sin(t*8)*.05,tilt:Math.sin(t*5)*.05});p.arms[0].rotation.set(-1.0-Math.sin(t*9)*.45,0,-.25);p.arms[1].rotation.set(-1.1+Math.sin(t*8)*.45,0,.25);k(u)}},
(sc,c)=>{const p=heroSet(sc,'flat');const m=loaf(0,0,0,sc,'#c9782c',2);m.scale.setScalar(1.35);const k=shot(c,{w:[3.3,3.1]});return(t,u)=>{const q=Math.min(1,t/.7),e=q*q*(3-2*q);p.live(t,0);p.arms[1].rotation.set(L(-.72,-1.42,e),0,L(0,-.5,e));m.position.set(L(1.5,.55,e),L(1.7,2.9,e),L(1.2,2.15,e));k(u)}},
(sc,c)=>{custSet(sc);const p=put(sc,{...GUY,kind:'happy'},0,0,0);const m=loaf(0,2.5,1.75,sc,'#c9782c',2);m.scale.setScalar(1.35);p.arms[0].rotation.set(-1.25,0,.55);p.arms[1].rotation.set(-1.25,0,-.55);const k=shot(c,{w:[3.2,3]});return(t,u)=>{p.live(t,0,{tilt:Math.sin(t*4)*.07});m.position.y=2.5+Math.sin(t*4)*.04;k(u)}},
(sc,c)=>{custSet(sc);const p=put(sc,GIRL,0,0,0);const k=shot(c,{w:[3.35,3.05]});return(t,u)=>{p.kind=talk('girl')?'calm':'happy';p.live(t,talk('girl'),{tilt:.05});p.arms[1].rotation.set(0,0,t<1.1?2.55+Math.sin(t*13)*.2:L(2.55,.05,Math.min(1,(t-1.1)/.4)));k(u)}},
(sc,c)=>{const p=heroSet(sc,'shock');const k=shot(c,{w:[2.9,2.15],at:.45});return(t,u)=>{p.live(t,0);k(u)}},
(sc,c)=>{const p=heroSet(sc,'calm');const k=shot(c,{w:[3.4,3.15],at:.44});return(t,u)=>{p.kind=u<.72?'frown':'squig';p.live(t,0,{look:Math.sin(t*2.2)*.16});k(u)}},
(sc,c)=>{custSet(sc);const p=put(sc,GIRL,0,0,0);const k=shot(c,{w:[3.1,2.7]});return(t,u)=>{p.live(t,talk('girl'),{tilt:L(0,.17,Math.min(1,t*1.6)),look:-.06});k(u)}},
(sc,c)=>{const p=heroSet(sc,'happy');const k=shot(c,{w:[3.1,2.75]});return(t,u)=>{const a=TM.talk.filter(q=>q[0]==='N'&&q[1]>=TM.frames[11]/30-.05&&q[2]<=TM.frames[12]/30+.1);const two=a.length>1&&TM.frames[11]/30+t>=a[1][1]-.06;p.kind=two?'squig':'happy';p.live(t,!two&&talk('N'),{look:two?.12:0});k(u)}},
(sc,c)=>{const r=FB(sc);const g=put(sc,{...GK,kind:'cry'},.9,0,-1.6,-.1,KID),b=put(sc,HK,-4.6,0,.6,Math.PI/2-.2,KID);const um=umbrella();um.scale.setScalar(.85);um.position.set(1.1,6.1,.5);b.add(um);b.arms[1].rotation.x=-1.5;const k=free(c,[-3.4,5.4,18],[-2.4,4.9,15.6],[-1.1,3.3,-1],[-1,3.2,-1],33);return(t,u)=>{r(t);g.live(t,0,{nod:.18});b.position.x=-4.8+t*.95;b.live(t,0);const a=Math.sin(t*6.5)*.42;b.legs[0].rotation.x=a;b.legs[1].rotation.x=-a;k(u)}},
(sc,c)=>{const r=FB(sc);const g=put(sc,{...GK,kind:'cry'},0,0,0);const k=shot(c,{w:[3.3,2.9]});return(t,u)=>{r(t);g.live(t,Math.sin(t*2)>-.6,{nod:.08});k(u)}},
(sc,c)=>{const r=FB(sc);const b=put(sc,HK,-1.75,0,0,1.15),g=put(sc,{...GK,kind:'frown'},1.75,0,0,-1.15);const um=umbrella();sc.add(um);const k=shot(c,{w:[5.6,5],y:4.3,at:.46});return(t,u)=>{r(t);const q=Math.min(1,t/1.1),e=q*q*(3-2*q);b.live(t,0,{look:.1});g.kind=t>.9?'shock':'cry';g.live(t,0,{look:-.1});b.arms[1].rotation.x=-1.35;g.arms[0].rotation.x=-1.2*e;um.position.set(L(-.6,.75,e),6.75,.55);um.rotation.z=L(.12,-.1,e);k(u)}},
(sc,c)=>{const r=FB(sc);const g=put(sc,GK,0,0,0);const um=umbrella();um.position.set(.62,6.75,.25);um.rotation.z=-.1;sc.add(um);g.arms[1].rotation.set(-1.15,0,-.3);const k=shot(c,{w:[3.7,3.2],at:.47});return(t,u)=>{r(t);const s=TM.frames[15]/30+t;const tk=t>.35&&t<1.55;g.kind=tk?'calm':'happy';g.live(t,tk,{tilt:.06});k(u)}},
(sc,c)=>{custSet(sc);const p=put(sc,GIRL,0,0,0);const k=shot(c,{w:[2.75,2.3],at:.43});return(t,u)=>{p.kind=talk('girl')||t<1.3?'calm':'happy';p.live(t,talk('girl'),{tilt:.04});k(u)}},
(sc,c)=>{const p=heroSet(sc,'cry');const k=shot(c,{w:[3.2,2.65]});return(t,u)=>{p.live(t,0,{nod:Math.sin(t*9)*.02});p.position.y=Math.sin(t*17)*.012;k(u)}},
(sc,c)=>{lights(sc,{bg:'#d9e6ff',gnd:'#c8c0d8'});menuWall(sc,{c:'#c3d6fb',board:0});counter(sc,{y:1.6,z:2.2});const d=dog();sc.add(d);const k=shot(c,{y:4.45,w:[3.5,2.8],at:.42});return(t,u)=>{d.live(t,talk('dog'));k(u)}}
];
