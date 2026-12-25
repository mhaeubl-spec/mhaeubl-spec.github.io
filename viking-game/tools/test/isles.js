const {chromium}=require('playwright');const fs=require('fs');const path=require('path');
(async()=>{const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});
 const W=+process.env.W||800,H=+process.env.H||500;
 const pg=await b.newPage({viewport:{width:W,height:H}});const errs=[];pg.on('pageerror',e=>errs.push(e.message));pg.on('console',m=>{if(m.type()==='error')errs.push('console:'+m.text());});
 await pg.route('**/cdn.jsdelivr.net/**',r=>r.fulfill({path:path.join(__dirname,'node_modules/three/build/three.min.js'),contentType:'application/javascript'}));
 await pg.route('**/fonts.googleapis.com/**',r=>r.fulfill({body:'',contentType:'text/css'}));
 const html='<!doctype html><html lang="de"><head><meta charset="utf-8"></head><body>'+fs.readFileSync('../fjordheim.html','utf8')+'</body></html>';
 await pg.route('http://local.test/**',r=>r.fulfill({body:html,contentType:'text/html'}));
 const t0=Date.now();
 await pg.goto('http://local.test/#debug');try{await pg.waitForFunction(()=>window.__fj&&__fj.mode==='title',null,{timeout:180000});}catch(e){console.log('LOAD FAIL',errs);await b.close();return;}
 console.log('loaded in',(Date.now()-t0)/1000,'s',errs.join('|'));
 await pg.click('#bNew');await pg.waitForTimeout(500);
 const ev=(f,a)=>pg.evaluate(f,a);const log=async l=>console.log(l,JSON.stringify(await ev(()=>({mode:__fj.mode,near:__fj.near,pos:[+__fj.P.pos.x.toFixed(1),+__fj.P.pos.z.toFixed(1)],ship:[+__fj.ship.position.x.toFixed(1),+__fj.ship.position.z.toFixed(1)],at:__fj.shipAt,coins:__fj.P.coins,gear:__fj.P.gear,bag:__fj.P.bag,sea:__fj.Q.sea,en:__fj.enemies.length}))));
 const shot=async n=>{await pg.waitForTimeout(1200);await pg.screenshot({path:`../isl-${n}.png`});};
 await ev(()=>{__fj.launch();const d=__fj.DOCKS[0];__fj.tp(d.px,d.pz-1);__fj.P.face=Math.PI;});await pg.waitForTimeout(800);
 await log('at dock');await shot('dock-main');
 await pg.keyboard.press('KeyE');await pg.waitForTimeout(800);await log('boarded');
 await pg.keyboard.down('KeyW');await pg.waitForTimeout(6000);await pg.keyboard.up('KeyW');await log('after W');await shot('sailing');
 for(const I of await ev(()=>__fj.ISLANDS.map(I=>I.id))){
   await ev(id=>{const d=__fj.DOCKS.find(d=>d.id===id);__fj.shipTo(d.bx+d.ux*18,d.bz+d.uz*18,Math.atan2(-d.ux,-d.uz));},I);await pg.waitForTimeout(1500);
   await log('near '+I);await shot('approach-'+I);
   await pg.keyboard.press('KeyE');await pg.waitForFunction(()=>__fj.mode==='play',null,{timeout:240000});await pg.waitForTimeout(500);
   await log('docked '+I);await shot('docked-'+I);
   // walk to the trader
   await ev(id=>{const I=__fj.ISLANDS.find(I=>I.id===id);const [x,z]=I.tp;const [sx,sz]=[I.sx,I.sz];const dx=sx-x,dz=sz-z,l=Math.hypot(dx,dz);__fj.tp(x+dx/l*1.6,z+dz/l*1.6);__fj.P.face=Math.atan2(-dx,-dz);__fj.cam.yaw=__fj.P.face+Math.PI+.5;__fj.cam.pitch=.35;},I);
   await pg.waitForTimeout(800);await log('trader '+I);await shot('yard-'+I);
   // board again from the island pier
   await ev(id=>{const d=__fj.DOCKS.find(d=>d.id===id);__fj.tp(d.px,d.pz);},I);await pg.waitForTimeout(800);await log('island pier '+I);
   await pg.keyboard.press('KeyE');await pg.waitForTimeout(600);await log('re-boarded '+I);
 }
 // shop
 await ev(()=>{const d=__fj.DOCKS[1];__fj.shipTo(d.bx+d.ux*15,d.bz+d.uz*15);});await pg.keyboard.press('KeyE');await pg.waitForFunction(()=>__fj.mode==='play',null,{timeout:240000});
 await ev(()=>{const I=__fj.ISLANDS[0];const [x,z]=I.tp;const dx=I.sx-x,dz=I.sz-z,l=Math.hypot(dx,dz);__fj.tp(x+dx/l*1.6,z+dz/l*1.6);__fj.P.coins=500;});await pg.waitForTimeout(800);
 await log('at solveig');await pg.keyboard.press('KeyE');await pg.waitForTimeout(800);await shot('talk');
 await pg.click('#dlg button >> nth=0').catch(e=>console.log('no dlg button',e.message));await pg.waitForTimeout(800);await log('shop open');
 const btns=await pg.$$eval('#gearL button',bs=>bs.map(b=>b.textContent+(b.disabled?'(x)':'')));console.log('shop buttons',btns);
 await pg.click('#gearL .item:nth-child(3) button');await pg.waitForTimeout(400);await pg.click('#gearL .item:nth-child(4) button');await pg.waitForTimeout(400);
 await pg.click('#gearL .item:nth-child(6) button');await pg.waitForTimeout(400);
 await log('bought');await shot('shop');
 await pg.click('#bGearClose');await pg.waitForTimeout(300);await pg.keyboard.press('KeyI');await pg.waitForTimeout(500);await shot('inventory');
 await pg.keyboard.press('KeyI');await pg.waitForTimeout(300);
 await ev(()=>{__fj.cam.yaw=__fj.P.face+.3;__fj.cam.pitch=.25;__fj.cam.dist=5;});await shot('eira-geared');
 await log('end');console.log('ERRORS:',errs.join('|')||'none');
 await b.close();})();
