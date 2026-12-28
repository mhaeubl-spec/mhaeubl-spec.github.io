// Measures how far the terrain rises into each ship's hull and screenshots each ship.
const {chromium}=require('playwright');const fs=require('fs');const path=require('path');
(async()=>{const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});
 const pg=await (await b.newContext({viewport:{width:1280,height:720}})).newPage();const errs=[];pg.on('pageerror',e=>errs.push(e.message));
 const html='<!doctype html><html lang="de"><head><meta charset="utf-8"></head><body>'+fs.readFileSync('../fjordheim.html','utf8')+'</body></html>';
 await pg.route('**/cdn.jsdelivr.net/**',r=>r.fulfill({path:path.join(__dirname,'node_modules/three/build/three.min.js'),contentType:'application/javascript'}));
 await pg.route('**/fonts.googleapis.com/**',r=>r.fulfill({body:'',contentType:'text/css'}));
 await pg.route('http://local.test/**',r=>r.fulfill({body:html,contentType:'text/html'}));
 await pg.goto('http://local.test/#debug');await pg.waitForFunction(()=>window.__fj&&__fj.mode==='title',null,{timeout:120000});
 await pg.click('#bNew');await pg.waitForTimeout(800);await pg.evaluate(()=>{__fj.launch();__fj.P.maxHp=99999;__fj.P.hp=99999;});
 const tag=process.argv[2]||'a';const ev=(f,a)=>pg.evaluate(f,a),W=ms=>pg.waitForTimeout(ms);
 await ev(()=>{for(const e of __fj.enemies)e.stun=9999;});
 const shot=async(name,fn,arg)=>{await ev(fn,arg);await W(3500);await pg.screenshot({path:`../m-${tag}-${name}.png`});};
 // Eira's face, close up, next to Bjarke
 await shot('face',()=>{const p=__fj.npcs.chief.pos;__fj.tp(p.x-1.3,p.z+1.6);__fj.P.face=Math.PI*.15;__fj.cam.yaw=Math.PI*.15;__fj.cam.pitch=.12;__fj.cam.dist=2.6;});
 await shot('chief',()=>{const p=__fj.npcs.chief.pos;__fj.tp(p.x+.2,p.z+2.4);__fj.P.face=Math.PI;__fj.cam.yaw=Math.PI*1.08;__fj.cam.pitch=.05;__fj.cam.dist=1.6;});
 await shot('people',()=>{__fj.tp(2,14);__fj.cam.yaw=0.35;__fj.cam.pitch=.2;__fj.cam.dist=7;});
 await shot('forest',()=>{const I=__fj.ISLANDS.find(I=>I.id==='troll')||__fj.ISLANDS[3];__fj.tp(I.x+6,I.z+6);__fj.cam.yaw=1;__fj.cam.pitch=.12;__fj.cam.dist=9;});
 await shot('homewood',()=>{__fj.tp(-30,-30);__fj.cam.yaw=2.2;__fj.cam.pitch=.15;__fj.cam.dist=10;});
 await shot('snow',()=>{const I=__fj.ISLANDS.find(I=>I.biome==='snow');__fj.tp(I.yard.x,I.yard.z);__fj.cam.yaw=Math.atan2(I.yard.x-I.x,I.yard.z-I.z)+Math.PI;__fj.cam.pitch=.18;__fj.cam.dist=14;});
 await shot('roof',()=>{const h=__fj.HOUSES[1];__fj.tp(h.x+h.s*(h.wid/2+6)+h.c*3,h.z+h.c*(h.wid/2+6)-h.s*3);__fj.cam.yaw=Math.atan2(h.s,h.c)+.7;__fj.cam.pitch=.42;__fj.cam.dist=12;});
 console.log('tris',await ev(()=>__fj.POST?'post':'nopost'));
 console.log('ERRORS:',errs.join('|')||'none');await b.close();})();
