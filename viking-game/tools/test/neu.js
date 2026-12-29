const {chromium}=require('playwright');const fs=require('fs');const path=require('path');
(async()=>{const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});
 const pg=await (await b.newContext({viewport:{width:800,height:500}})).newPage();const errs=[];pg.on('pageerror',e=>errs.push(e.message));
 const html='<!doctype html><html lang="de"><head><meta charset="utf-8"></head><body>'+fs.readFileSync('../fjordheim.html','utf8')+'</body></html>';
 await pg.route('**/cdn.jsdelivr.net/**',r=>r.fulfill({path:path.join(__dirname,'node_modules/three/build/three.min.js'),contentType:'application/javascript'}));
 await pg.route('**/fonts.googleapis.com/**',r=>r.fulfill({body:'',contentType:'text/css'}));
 await pg.route('http://local.test/**',r=>r.fulfill({body:html,contentType:'text/html'}));
 const t0=Date.now();await pg.goto('http://local.test/#debug');
 try{await pg.waitForFunction(()=>window.__fj&&__fj.mode==='title',null,{timeout:120000});}catch(e){console.log('LOAD FAIL',errs);process.exit(1);}
 console.log('load',(Date.now()-t0)/1000);await pg.click('#bNew');await pg.waitForTimeout(800);
 console.log(JSON.stringify(await pg.evaluate(()=>__fj.ISLANDS.slice(11).map(I=>({id:I.id,yard:[I.yard.x|0,I.yard.z|0],chest:[I.chest.x|0,I.chest.z|0],spawns:I.spawns.map(s=>s.type).join(','),castle:!!I.castle,fields:I.fields.length,beams:I.beams.length,raidersToVil:I.spawns.map(s=>Math.round(Math.hypot(s.x-I.vil.x,s.z-I.vil.z))).join(','),chestToVil:Math.round(Math.hypot(I.chest.x-I.vil.x,I.chest.z-I.vil.z)),beamsToVil:I.beams.map(b=>Math.round(Math.hypot(b.x-I.vil.x,b.z-I.vil.z))).join(',')})))));
 await pg.evaluate(()=>{__fj.launch();__fj.P.maxHp=99999;__fj.P.hp=99999;});
 const shots=[['neu','vil',0.55,34],['neu','gate',0.3,16],['neu','hall',0.35,14],['neu','chest',0.45,16],['neu','field',0.5,14]];
 for(const [id,what,pitch,dist] of shots){
   await pg.evaluate(([id,what,pitch,dist])=>{const I=__fj.ISLANDS.find(I=>I.id===id);let p=I.yard,yaw=Math.atan2(I.dx,I.dz)+Math.PI;
     if(what==='chest'){p=I.chest;yaw=Math.atan2(I.chest.x-I.x,I.chest.z-I.z);}
     if(what==='castle'){p={x:I.castle.x+I.dx*14,z:I.castle.z+I.dz*14};yaw=Math.atan2(I.dx,I.dz);}
     if(what==='yard'){p=I.yard;yaw=Math.atan2(I.dx,I.dz)+.5;}
     if(what.startsWith('cove')){const c=I.coves[+what[4]]||I.coves[0];p={x:c.x+Math.sin(c.face||0)*2,z:c.z};yaw=Math.atan2(c.x-I.x,c.z-I.z);}
     if(what==='vil'){p=I.vil;yaw=Math.atan2(I.dx,I.dz);}
     if(what==='gate'){const g=I.gate,ox=(g.gx-I.vil.x)/16,oz=(g.gz-I.vil.z)/16;p={x:g.gx+ox*5,z:g.gz+oz*5};yaw=Math.atan2(ox,oz);}
     if(what==='hall'){const [hx,hz]=I.L2(-3,0);p={x:hx,z:hz};const [ax,az]=I.L2(-7.5,0);yaw=Math.atan2(hx-ax,hz-az);}
     if(what==='field'&&I.fields[0]){p=I.fields[0];yaw=0;}
     
     for(const e of __fj.enemies)if(Math.hypot(e.m.g.position.x-p.x,e.m.g.position.z-p.z)<12)e.stun=999;
     __fj.tp(p.x,p.z);__fj.cam.yaw=yaw;__fj.cam.pitch=pitch;__fj.cam.dist=dist;},[id,what,pitch,dist]);
   await pg.waitForTimeout(3500);await pg.screenshot({path:`../n-${id}-${what}.png`});}
 const ev=(f,a)=>pg.evaluate(f,a),W=ms=>pg.waitForTimeout(ms);
 const Qs=async l=>console.log(l,JSON.stringify(await ev(()=>({n:__fj.Q.neu,wave:__fj.neuWave?__fj.neuWave.filter(e=>!e.dead).length:null,coins:__fj.P.coins,bag:__fj.P.bag,hall:__fj.NEU.hall.visible,mode:__fj.mode,near:__fj.near}))));
 const talk=async(key,choices,lbl)=>{await ev(k=>{const p=__fj.npcs[k].pos;__fj.tp(p.x+1,p.z+1);},key);await W(700);
   const nr=await ev(()=>__fj.near);if(nr!==key)console.log('  WARN near',nr);
   await pg.keyboard.press('KeyE');await W(500);
   for(const c of choices){if(await ev(()=>__fj.mode)!=='dialog')break;await pg.click(`#dlg button >> nth=${c}`).catch(e=>console.log('  no button',c));await W(400);}
   for(let i=0;i<3&&await ev(()=>__fj.mode)==='dialog';i++){await pg.keyboard.press('Escape');await W(300);}await Qs(lbl);};
 await ev(()=>{for(const e of __fj.enemies)e.stun=9999;});
 await talk('solveig',[0],'start');
 await ev(()=>{const p=__fj.NEU.beams[0];__fj.tp(p.x+1.6,p.z);__fj.cam.dist=6;__fj.cam.pitch=.5;});await W(1500);await pg.screenshot({path:'../n-beam.png'});
 for(const b of await ev(()=>__fj.NEU.beams.map(p=>[p.x,p.z]))){await ev(([x,z])=>__fj.tp(x,z),b);await W(800);}
 await Qs('beams');
 await talk('solveig',[0],'to bjarke');
 await talk('chief',[0],'banner');
 await talk('solveig',[0],'raid');
 await W(1500);await ev(()=>{const e=__fj.neuWave[0].m.g.position;__fj.cam.dist=16;__fj.cam.pitch=.45;});await pg.screenshot({path:'../n-raid.png'});
 for(let k=0;k<3;k++){await ev(()=>{if(__fj.neuWave)for(const e of __fj.neuWave)if(!e.dead)__fj.hit(e,99999);});await W(900);}
 await Qs('wave beaten');
 await talk('solveig',[0],'reward');
 await ev(()=>{const [hx,hz]=__fj.NEU.L2(-1,0),[ax,az]=__fj.NEU.L2(-7.5,0);__fj.tp(hx,hz);__fj.cam.yaw=Math.atan2(hx-ax,hz-az);__fj.cam.dist=13;__fj.cam.pitch=.3;});await W(2500);await pg.screenshot({path:'../n-hall-done.png'});
 await ev(()=>__fj.save());await pg.reload();await pg.waitForFunction(()=>window.__fj&&__fj.mode==='title',null,{timeout:120000});await pg.click('#bCont');await W(1500);
 console.log('reload',JSON.stringify(await ev(()=>({n:__fj.Q.neu,hall:__fj.NEU.hall.visible,frame:__fj.NEU.hallFrame.visible}))));
 // a save made during the raid brings the raiders back when Eira returns
 await ev(()=>{__fj.Q.neu.s=5;__fj.save();});await pg.reload();await pg.waitForFunction(()=>window.__fj&&__fj.mode==='title',null,{timeout:120000});await pg.click('#bCont');await W(1500);
 await ev(()=>{const p=__fj.solveig.pos;__fj.tp(p.x+1,p.z+1);});await W(1200);console.log('raid after reload: wave',await ev(()=>__fj.neuWave&&__fj.neuWave.length));
 console.log('ERRORS:',errs.join('|')||'none');await b.close();})();
