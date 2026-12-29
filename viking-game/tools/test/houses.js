// Measures how far the terrain rises into each ship's hull and screenshots each ship.
const {chromium}=require('playwright');const fs=require('fs');const path=require('path');
(async()=>{const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});
 const pg=await (await b.newContext({viewport:{width:800,height:500}})).newPage();const errs=[];pg.on('pageerror',e=>errs.push(e.message));
 const html='<!doctype html><html lang="de"><head><meta charset="utf-8"></head><body>'+fs.readFileSync('../fjordheim.html','utf8')+'</body></html>';
 await pg.route('**/cdn.jsdelivr.net/**',r=>r.fulfill({path:path.join(__dirname,'node_modules/three/build/three.min.js'),contentType:'application/javascript'}));
 await pg.route('**/fonts.googleapis.com/**',r=>r.fulfill({body:'',contentType:'text/css'}));
 await pg.route('http://local.test/**',r=>r.fulfill({body:html,contentType:'text/html'}));
 await pg.goto('http://local.test/#debug');await pg.waitForFunction(()=>window.__fj&&__fj.mode==='title',null,{timeout:120000});
 await pg.click('#bNew');await pg.waitForTimeout(800);await pg.evaluate(()=>{__fj.launch();__fj.P.maxHp=99999;__fj.P.hp=99999;});
 const ev=(f,a)=>pg.evaluate(f,a),W=ms=>pg.waitForTimeout(ms);
 await ev(()=>{for(const e of __fj.enemies)e.stun=9999;});
 console.log('houses',JSON.stringify(await ev(()=>{const out=[];for(const h of __fj.HOUSES){let poke=-9;
   for(let u=-h.len/2;u<=h.len/2;u+=.4)for(let v=-h.wid/2;v<=h.wid/2;v+=.4){const x=h.x+h.c*u+h.s*v,z=h.z-h.s*u+h.c*v;poke=Math.max(poke,__fj.gH(x,z)-h.fy);}
   out.push([Math.round(h.x),Math.round(h.z),h.len,h.chests.length,+poke.toFixed(2)]);}return {n:out.length,chests:__fj.HCHESTS.length,worstPoke:Math.max(...out.map(o=>o[4])),list:out};})));
 const L=(h,u,v)=>[h.x+h.c*u+h.s*v,h.z-h.s*u+h.c*v];
 // pick the chief's hall and a small house at home
 const pickH=async(x,z)=>ev(([x,z])=>__fj.HOUSES.indexOf(__fj.HOUSES.reduce((a,b)=>Math.hypot(b.x-x,b.z-z)<Math.hypot(a.x-x,a.z-z)?b:a)),[x,z]);
 const hall=await pickH(0,-6),small=await pickH(-19,4);
 const view=async(hi,u,v,yawOff,name,pitch=.35,dist=11)=>{await ev(([hi,u,v,yo,p,d])=>{const h=__fj.HOUSES[hi],x=h.x+h.c*u+h.s*v,z=h.z-h.s*u+h.c*v;__fj.tp(x,z);
     __fj.P.face=Math.atan2(-h.s,-h.c);__fj.cam.yaw=Math.atan2(h.s,h.c)+yo;__fj.cam.pitch=p;__fj.cam.dist=d;},[hi,u,v,yawOff,pitch,dist]);await W(3500);await pg.screenshot({path:`../h-${name}.png`});};
 await view(hall,0,8,.5,'hall-out');
 await view(hall,1.5,1.8,.5,'hall-in');
 console.log('hall roof fade',JSON.stringify(await ev(()=>({k:__fj.HIN.k,w:__fj.roofU.b.value.w}))));
 await view(small,0,4.5,.4,'small-out');
 await view(small,.3,.9,.5,'small-in');
 // walk in through the door with the keyboard
 await ev(hi=>{const h=__fj.HOUSES[hi],x=h.x+h.s*(h.wid/2+3),z=h.z+h.c*(h.wid/2+3);__fj.tp(x,z);__fj.cam.yaw=Math.atan2(h.s,h.c);__fj.cam.pitch=.35;__fj.cam.dist=9;},small);await W(500);
 await pg.keyboard.down('KeyW');let t0=Date.now();while(Date.now()-t0<9000){await W(300);if(await ev(hi=>{const h=__fj.HOUSES[hi],dx=__fj.P.pos.x-h.x,dz=__fj.P.pos.z-h.z;return h.s*dx+h.c*dz<0.4;},small))break;}await pg.keyboard.up('KeyW');
 console.log('walked in',JSON.stringify(await ev(hi=>{const h=__fj.HOUSES[hi],dx=__fj.P.pos.x-h.x,dz=__fj.P.pos.z-h.z;return {lx:+(h.c*dx-h.s*dz).toFixed(2),lz:+(h.s*dx+h.c*dz).toFixed(2),inside:__fj.houseAt(__fj.P.pos.x,__fj.P.pos.z)===h,y:+__fj.P.pos.y.toFixed(2),fy:+h.fy.toFixed(2)};},small)));
 await ev(hi=>{const h=__fj.HOUSES[hi],x=h.x+h.s*(h.wid/2+3.5),z=h.z+h.c*(h.wid/2+3.5);__fj.tp(x,z);__fj.cam.yaw=Math.atan2(h.s,h.c);__fj.cam.pitch=.35;__fj.cam.dist=9;},hall);await W(500);
 await pg.keyboard.down('KeyW');t0=Date.now();while(Date.now()-t0<12000){await W(300);if(await ev(hi=>__fj.houseAt(__fj.P.pos.x,__fj.P.pos.z)===__fj.HOUSES[hi],hall))break;}await pg.keyboard.up('KeyW');
 console.log('walked into hall past Bjarke',await ev(hi=>__fj.houseAt(__fj.P.pos.x,__fj.P.pos.z)===__fj.HOUSES[hi],hall));
 // walls hold: push hard towards each wall from inside
 console.log('wall test',JSON.stringify(await ev(()=>{const res=[];for(const h of __fj.HOUSES.slice(0,12)){for(const [du,dv] of [[0,-1],[1,0],[-1,0],[0,1]]){
     const p={x:h.x+h.c*0+h.s*.9,z:h.z-h.s*0+h.c*.9};if(dv===1){p.x=h.x+h.c*(h.len/2-1.6)+h.s*.9;p.z=h.z-h.s*(h.len/2-1.6)+h.c*.9;}
     const wx=h.c*du+h.s*dv,wz=-h.s*du+h.c*dv;for(let i=0;i<120;i++)__fj.moveEntity(p,wx*.08,wz*.08,.4);
     const dx=p.x-h.x,dz=p.z-h.z,lx=h.c*dx-h.s*dz,lz=h.s*dx+h.c*dz;res.push(Math.abs(lx)<h.len/2&&Math.abs(lz)<h.wid/2?1:0);}}return res.join('');})));
 // open the chests of the small house
 const before=await ev(()=>({c:__fj.P.coins,b:__fj.P.bag.length}));
 for(const ci of await ev(hi=>__fj.HOUSES[hi].chests.map(c=>c.id),small)){
   await ev(ci=>{const c=__fj.HCHESTS[ci],g=c.g,f=g.rotation.y;__fj.tp(g.position.x+Math.sin(f)*1.2,g.position.z+Math.cos(f)*1.2);},ci);await W(700);
   const nr=await ev(()=>__fj.near);await pg.keyboard.press('KeyE');await W(900);
   console.log('chest',ci,'near',nr,JSON.stringify(await ev(ci=>({open:__fj.HCHESTS[ci].open,coins:__fj.P.coins,bag:__fj.P.bag,toast:(document.querySelector('#toast')||{}).textContent||''}),ci)));}
 await W(1200);await view(small,-.6,.6,2.4,'small-chest',.9,7);
 await ev(()=>__fj.save());await pg.reload();await pg.waitForFunction(()=>window.__fj&&__fj.mode==='title',null,{timeout:120000});await pg.click('#bCont');await W(1500);
 console.log('after reload',JSON.stringify(await ev(hi=>({open:__fj.HOUSES[hi].chests.map(c=>c.open),house:__fj.Q.house}),small)));
 // a house on an island: the trader hut on Bernsteinholm
 const isl=await ev(()=>{const I=__fj.ISLANDS[0];return __fj.HOUSES.indexOf(__fj.HOUSES.reduce((a,b)=>Math.hypot(b.x-I.x,b.z-I.z)<Math.hypot(a.x-I.x,a.z-I.z)?b:a));});
 await view(isl,.2,.7,.6,'isle-in');
 const got=[];for(const ci of await ev(()=>__fj.HOUSES.slice(0,5).flatMap(h=>h.chests).filter(c=>!c.open).map(c=>c.id))){
   await ev(ci=>{const c=__fj.HCHESTS[ci],g=c.g,f=g.rotation.y;__fj.tp(g.position.x+Math.sin(f)*1.2,g.position.z+Math.cos(f)*1.2);},ci);await W(600);
   const c0=await ev(()=>__fj.P.coins);await pg.keyboard.press('KeyE');await W(700);got.push(await ev(([ci,c0])=>__fj.HCHESTS[ci].open?(__fj.P.coins>c0?'+'+(__fj.P.coins-c0):'item'):'closed',[ci,c0]));}
 console.log('home chests',got.join(' '),'bag',JSON.stringify(await ev(()=>__fj.P.bag)));
 console.log('ERRORS:',errs.join('|')||'none');await b.close();})();
