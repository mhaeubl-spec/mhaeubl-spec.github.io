const {chromium}=require('playwright');const fs=require('fs');const path=require('path');
(async()=>{const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});
 const pg=await (await b.newContext({viewport:{width:800,height:500}})).newPage();const errs=[];pg.on('pageerror',e=>errs.push(e.message));pg.on('console',m=>{if(m.type()==='error'||/shader|WebGL/i.test(m.text()))errs.push(m.text().slice(0,300));});
 const html='<!doctype html><html lang="de"><head><meta charset="utf-8"></head><body>'+fs.readFileSync('../fjordheim.html','utf8')+'</body></html>';
 await pg.route('**/cdn.jsdelivr.net/**',r=>r.fulfill({path:path.join(__dirname,'node_modules/three/build/three.min.js'),contentType:'application/javascript'}));
 await pg.route('**/fonts.googleapis.com/**',r=>r.fulfill({body:'',contentType:'text/css'}));
 await pg.route('http://local.test/**',r=>r.fulfill({body:html,contentType:'text/html'}));
 await pg.goto('http://local.test/#debug');await pg.waitForFunction(()=>window.__fj&&__fj.mode==='title',null,{timeout:90000});await pg.click('#bNew');await pg.waitForTimeout(500);
 await pg.evaluate(()=>{__fj.launch();__fj.P.maxHp=9999;__fj.P.hp=9999;for(const e of __fj.enemies){e.hp=0;}});
 const spots=await pg.evaluate(()=>{const I=__fj.ISLANDS.find(I=>I.id==='trollwald');return [['troll',I.x+I.px*-8+6,I.z+I.pz*-8],['home',-28,-30]];});
 for(const [n,x,z] of spots){await pg.evaluate(([x,z])=>{__fj.tp(x,z);__fj.cam.yaw=.6;__fj.cam.pitch=.32;__fj.cam.dist=11;},[x,z]);
   await pg.evaluate(()=>window.__fadeOff=1);
   await pg.addScriptTag({content:"(function k(){if(window.__fadeOff)for(const o of []);})()"});
   await pg.waitForTimeout(2500);
   // before: disable radius
   await pg.evaluate(()=>{__fj.fadeU.r.value=0.001;__fj.fadeU.c.value.set(0,-9999,0);__fj.__nofade=1;});await pg.waitForTimeout(1200);await pg.screenshot({path:`../fade-${n}-off.png`});
   await pg.evaluate(()=>{__fj.fadeU.r.value=7;__fj.__nofade=0;});await pg.waitForTimeout(1500);await pg.screenshot({path:`../fade-${n}-on.png`});}
 console.log('ERR',errs.join('|')||'none');await b.close();})();
