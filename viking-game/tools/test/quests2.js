const {chromium}=require('playwright');const fs=require('fs');const path=require('path');
(async()=>{const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});
 const ctx=await b.newContext({viewport:{width:800,height:500}});
 const html='<!doctype html><html lang="de"><head><meta charset="utf-8"></head><body>'+fs.readFileSync('../fjordheim.html','utf8')+'</body></html>';
 const errs=[];
 const open=async()=>{const pg=await ctx.newPage();pg.on('pageerror',e=>errs.push(e.message));
  await pg.route('**/cdn.jsdelivr.net/**',r=>r.fulfill({path:path.join(__dirname,'node_modules/three/build/three.min.js'),contentType:'application/javascript'}));
  await pg.route('**/fonts.googleapis.com/**',r=>r.fulfill({body:'',contentType:'text/css'}));
  await pg.route('http://local.test/**',r=>r.fulfill({body:html,contentType:'text/html'}));
  const t0=Date.now();await pg.goto('http://local.test/#debug');try{await pg.waitForFunction(()=>window.__fj&&__fj.mode==='title',null,{timeout:90000});}catch(e){console.log('LOAD FAIL',errs);process.exit(1);}
  console.log('load',(Date.now()-t0)/1000);return pg;};
 let pg=await open();await pg.click('#bNew');await pg.waitForTimeout(500);
 const ev=(f,a)=>pg.evaluate(f,a);const W=ms=>pg.waitForTimeout(ms);
 const Qs=async l=>console.log(l,JSON.stringify(await ev(()=>{const q=__fj.Q;return {f:q.floats,r:q.raven,fi:{s:q.fire.s,t:Math.round(q.fire.t)},t:q.troll,ru:q.runes,coins:__fj.P.coins,cakes:__fj.P.cakes,w:__fj.P.gear.weapon,bag:__fj.P.bag,mode:__fj.mode,near:__fj.near};})));
 const talk=async(key,choices,lbl)=>{await ev(k=>{const n=__fj.npcs[k],p=n.pos;__fj.tp(p.x+1.1,p.z+1.1);},key);await W(700);
   const nr=await ev(()=>__fj.near);if(nr!==key)console.log('  WARN near',nr,'wanted',key);
   await pg.keyboard.press('KeyE');await W(500);
   for(const c of choices){const t=await pg.$$eval('#dlg button',bs=>bs.map(b=>b.textContent));await pg.click(`#dlg button >> nth=${c}`).catch(e=>console.log('  no button',c,t));await W(400);}
   if(await ev(()=>__fj.mode)==='dialog'){await pg.keyboard.press('Escape');await W(300);}if(await ev(()=>__fj.mode)==='dialog'){await pg.click('#dlg button >> nth=-1').catch(()=>{});await W(300);}
   if(lbl)await Qs(lbl);};
 const go=async(x,z)=>{await ev(([x,z])=>__fj.tp(x,z),[x,z]);await W(700);};
 const info=await ev(()=>__fj.ISLANDS.map(I=>({id:I.id,rune:!!I.rune,floats:(I.floats||[]).length,amber:!!I.amber,ice:!!I.ice,obs:!!I.obsidian,ember:!!I.ember,dig:!!I.dig,lava:(I.lava||[]).length,kp:!!I.kp,grum:!!I.grum,spawns:I.spawns.map(s=>s.type).join(',')})));
 console.log(JSON.stringify(info));
 await ev(()=>{__fj.launch();__fj.P.coins=200;__fj.P.lvl=8;__fj.P.maxHp=240;__fj.P.hp=240;});
 // new islands: look around
 for(const id of ['trollwald','glutholm']){await ev(id=>{const I=__fj.ISLANDS.find(I=>I.id===id);__fj.tp(I.yard.x,I.yard.z);__fj.cam.yaw=Math.atan2(I.dx,I.dz)+Math.PI+.4;__fj.cam.pitch=.4;__fj.cam.dist=13;},id);
   await W(2500);await pg.screenshot({path:`../q-yard-${id}.png`});}
 await ev(()=>{const I=__fj.ISLANDS.find(I=>I.id==='glutholm'),l=I.lava[0];__fj.tp(l.x+(l.x-I.x)*.0+l.r+3,l.z+l.r+3);__fj.cam.yaw=Math.PI/4;__fj.cam.pitch=.7;__fj.cam.dist=12;});await W(2500);await pg.screenshot({path:'../q-lava.png'});
 await ev(()=>{const I=__fj.ISLANDS.find(I=>I.id==='glutholm'),c=I.crater;__fj.tp(I.yard.x,I.yard.z);__fj.cam.yaw=Math.atan2(I.yard.x-c.x,I.yard.z-c.z);__fj.cam.pitch=.12;__fj.cam.dist=9;});await W(3000);await pg.screenshot({path:'../q-volcano.png'});
 await ev(()=>{__fj.Q.troll.s=1;__fj.syncQuests();const g=__fj.grum.pos,I=__fj.ISLANDS.find(I=>I.id==='trollwald');const a=__fj.grum.h.g.rotation.y;__fj.tp(g.x+Math.sin(a)*4,g.z+Math.cos(a)*4);__fj.cam.yaw=a;__fj.cam.pitch=.25;__fj.cam.dist=8;});await W(2500);await pg.screenshot({path:'../q-grumbold.png'});
 // runes
 await ev(()=>{__fj.Q.riddle.s=3;__fj.Q.sea.v=__fj.ISLANDS.map(I=>I.id);});
 await talk('gunnhild',[0],'runes start');
 const ans={bernstein:0,rabenfels:1,frost:2,trollwald:0,glutholm:1};
 for(const [id,a] of Object.entries(ans)){await talk('rs_'+id,[a,0]);}
 await Qs('stones');
 await ev(()=>{const r=__fj.ISLANDS[3].rune;__fj.tp(r.x+2.5,r.z+2.5);__fj.cam.yaw=Math.PI/4;__fj.cam.pitch=.3;__fj.cam.dist=7;});await W(1500);await pg.screenshot({path:'../q-rune.png'});
 await talk('gunnhild',[0],'runes done');
 await pg.keyboard.press('KeyJ');await W(800);await pg.screenshot({path:'../q-journal.png'});await pg.keyboard.press('KeyJ');await W(300);
 // in-progress HUD
 await ev(()=>{__fj.Q.fire.s=2;__fj.Q.fire.t=150;__fj.Q.raven.s=1;__fj.Q.raven.got=['amber'];const I=__fj.ISLANDS.find(I=>I.id==='glutholm');__fj.tp(I.yard.x,I.yard.z);});await W(1500);await pg.screenshot({path:'../q-hud.png'});
 await ev(()=>__fj.save());const before=await ev(()=>JSON.stringify(__fj.Q.troll)+JSON.stringify(__fj.Q.runes.lit));
 await pg.close();
 pg=await open();await pg.click('#bCont');await W(1500);
 console.log('reload',before,'=>',await pg.evaluate(()=>JSON.stringify(__fj.Q.troll)+JSON.stringify(__fj.Q.runes.lit)+' grumVis '+__fj.grum.h.g.visible+' grumEnemies '+__fj.enemies.filter(e=>e.type==='grumbold').length+' fire '+JSON.stringify(__fj.Q.fire)));
 console.log('ERRORS:',errs.join('|')||'none');await b.close();})();
