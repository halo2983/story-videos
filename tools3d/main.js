import {THREE} from './lib.js';import {S} from './shots.js';
let R,sc,c,cur=-1,up;
window.init=async(w,h)=>{await document.fonts.load('700 200px Fredoka');R=new THREE.WebGLRenderer({antialias:true,preserveDrawingBuffer:true});R.setSize(w,h,false);R.shadowMap.enabled=true;R.shadowMap.type=THREE.PCFSoftShadowMap;R.toneMapping=THREE.ACESFilmicToneMapping;R.toneMappingExposure=1.15;c=new THREE.PerspectiveCamera(45,w/h,.1,400);window.W=w;return S.length};
window.frame=(i,t,u)=>{if(i!==cur){if(sc)sc.traverse(o=>{o.geometry?.dispose();for(const m of[o.material].flat())if(m){m.map?.dispose();m.dispose()}});sc=new THREE.Scene();up=S[i](sc,c);cur=i}up(t,u);c.updateProjectionMatrix();R.render(sc,c);return R.domElement.toDataURL('image/jpeg',.95).slice(23)};
