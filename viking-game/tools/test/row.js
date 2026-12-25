const {chromium}=require('playwright');const fs=require('fs');const path=require('path');
(async()=>{const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});
 const ctx=await b.newContext({viewport:{width:800,height:500}});const errs=[];
 const html='<!doctype html><html lang="de"><head><meta charset="utf-8"></head><body>'+fs.readFileSync('../fjordheim.html','utf8')+'</body></html>';
 const open=async()=>{const pg=await ctx.newPage();pg.on('pageerror',e=>errs.push(e.message));
  await pg.route('**/cdn.jsdelivr.net/**',r=>r.fulfill({path:path.join(__dirname,'node_modules/three/build/three.min.js'),contentType:'application/javascript'}));
  await pg.route('**/fonts.googleapis.com/**',r=>r.fulfill({body:'',contentType:'text/css'}));
  await pg.route('http://local.test/**',r=>r.fulfill({body:html,contentType:'text/html'}));
  await pg.goto('http://local.test/#debug');await pg.waitForFunction(()=>window.__fj&&__fj.mode==='title',null,{timeout:90000});return pg;};
 let pg=await open();await pg.click('#bNew');await pg.waitForTimeout(800);
 const st=async l=>console.log(l,JSON.stringify(await pg.evaluate(()=>({mode:__fj.mode,near:__fj.near,row:__fj.ROW.on,spd:+__fj.ROW.spd.toFixed(2),land:!!__fj.ROW.land,boat:[+__fj.boat.position.x.toFixed(1),+__fj.boat.position.z.toFixed(1),+__fj.boat.rotation.y.toFixed(2)],P:[+__fj.P.pos.x.toFixed(1),+__fj.P.pos.y.toFixed(2),+__fj.P.pos.z.toFixed(1)],prompt:document.getElementById('prompt').hidden?'':document.getElementById('prompt').textContent}))));
 // walk onto the pier next to the boat
 await pg.evaluate(()=>{const b=__fj.boat.position;__fj.tp(b.x-2.2,b.z);__fj.cam.yaw=-Math.PI/2+.5;__fj.cam.pitch=.4;__fj.cam.dist=8;});await pg.waitForTimeout(1500);await st('on pier');
 await pg.screenshot({path:'../row-pier.png'});
 await pg.keyboard.press('KeyE');await pg.waitForTimeout(800);await st('boarded');
 await pg.keyboard.down('KeyW');await pg.waitForTimeout(12000);await pg.screenshot({path:'../row-rowing.png'});await st('rowing');
 await pg.keyboard.down('KeyA');await pg.waitForTimeout(8000);await pg.keyboard.up('KeyA');await pg.waitForTimeout(15000);await pg.keyboard.up('KeyW');await st('rowed');
 await pg.evaluate(()=>{__fj.cam.yaw=__fj.ROW.head+Math.PI+.9;__fj.cam.pitch=.3;__fj.cam.dist=6;});await pg.waitForTimeout(2000);await pg.screenshot({path:'../row-close.png'});
 // drive to the shore: put the boat near the beach south of the village and row towards land
 const shore=await pg.evaluate(()=>{for(let r=60;r<110;r+=1){for(let a=0;a<6.28;a+=.05){}}const b=__fj.boat.position;return null;});
 // row toward the island centre until landing is possible
 await pg.evaluate(()=>{const b=__fj.boat.position;__fj.ROW.head=Math.atan2(-b.x,-b.z);});
 await pg.keyboard.down('KeyW');for(let i=0;i<40;i++){await pg.waitForTimeout(1500);if(await pg.evaluate(()=>!!__fj.ROW.land))break;}await pg.keyboard.up('KeyW');await st('at shore');
 await pg.keyboard.press('KeyE');await pg.waitForTimeout(800);await st('landed');
 await pg.waitForTimeout(800);await pg.screenshot({path:'../row-landed.png'});
 await pg.keyboard.press('KeyE');await pg.waitForTimeout(800);await st('reboard');
 await pg.evaluate(()=>__fj.save());await pg.close();
 pg=await open();await pg.click('#bCont');await pg.waitForTimeout(1500);await st('reloaded');
 // far out: range limit
 await pg.evaluate(()=>{__fj.boat.position.set(0,0,108);__fj.boat.position.x=40;__fj.boat.position.z=100;});
 console.log('ERRORS:',errs.join('|')||'none');await b.close();})();
