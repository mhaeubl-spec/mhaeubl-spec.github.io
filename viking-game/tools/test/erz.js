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
 console.log(JSON.stringify(await pg.evaluate(()=>__fj.ISLANDS.slice(10).map(I=>({id:I.id,yard:[I.yard.x|0,I.yard.z|0],chest:[I.chest.x|0,I.chest.z|0],spawns:I.spawns.map(s=>s.type).join(','),castle:!!I.castle,mines:(I.mines||[]).map(m=>m.kind+':'+m.spots.length+':rails'+m.rails.length).join(' '),forge:!!I.forge})))));
 await pg.evaluate(()=>{__fj.launch();__fj.P.maxHp=99999;__fj.P.hp=99999;});
 const shots=[['erz','yard',0.42,26],['erz','mine0',0.4,13],['erz','mine1',0.4,13],['erz','chest',0.45,16],['erz','forge',0.3,9]];
 for(const [id,what,pitch,dist] of shots){
   await pg.evaluate(([id,what,pitch,dist])=>{const I=__fj.ISLANDS.find(I=>I.id===id);let p=I.yard,yaw=Math.atan2(I.dx,I.dz)+Math.PI;
     if(what==='chest'){p=I.chest;yaw=Math.atan2(I.chest.x-I.x,I.chest.z-I.z);}
     if(what==='castle'){p={x:I.castle.x+I.dx*14,z:I.castle.z+I.dz*14};yaw=Math.atan2(I.dx,I.dz);}
     if(what==='yard'){p=I.yard;yaw=Math.atan2(I.dx,I.dz)+.5;}
     if(what.startsWith('cove')){const c=I.coves[+what[4]]||I.coves[0];p={x:c.x+Math.sin(c.face||0)*2,z:c.z};yaw=Math.atan2(c.x-I.x,c.z-I.z);}
     if(what==='vil'){p=I.vil;yaw=Math.atan2(I.dx,I.dz);}
     if(what.startsWith('mine')){const m=I.mines[+what[4]];p={x:m.x+Math.sin(m.face)*7,z:m.z+Math.cos(m.face)*7};yaw=m.face;}
     if(what==='forge'){p={x:I.forge.x+(I.dx)*5,z:I.forge.z+(I.dz)*5};yaw=Math.atan2(I.dx,I.dz);}
     for(const e of __fj.enemies)if(Math.hypot(e.m.g.position.x-p.x,e.m.g.position.z-p.z)<12)e.stun=999;
     __fj.tp(p.x,p.z);__fj.cam.yaw=yaw;__fj.cam.pitch=pitch;__fj.cam.dist=dist;},[id,what,pitch,dist]);
   await pg.waitForTimeout(3500);await pg.screenshot({path:`../e-${id}-${what}.png`});}
 console.log('mine-chest distances',await pg.evaluate(()=>{const I=__fj.ISLANDS.find(I=>I.id==='erz');return I.mines.map(m=>Math.round(Math.hypot(m.x-I.chest.x,m.z-I.chest.z)));}));
 const ev=(f,a)=>pg.evaluate(f,a),W=ms=>pg.waitForTimeout(ms);
 const Qs=async l=>console.log(l,JSON.stringify(await ev(()=>({e:__fj.Q.erz,coins:__fj.P.coins,wpn:__fj.P.gear.weapon,mode:__fj.mode,near:__fj.near}))));
 const talk=async(choices,lbl)=>{await ev(()=>{const p=__fj.eitri.pos;__fj.tp(p.x+1,p.z+1);});await W(700);
   await pg.keyboard.press('KeyE');await W(500);
   for(const c of choices){if(await ev(()=>__fj.mode)!=='dialog')break;await pg.click(`#dlg button >> nth=${c}`).catch(e=>console.log('  no button',c));await W(400);}
   for(let i=0;i<3&&await ev(()=>__fj.mode)==='dialog';i++){await pg.keyboard.press('Escape');await W(300);}await Qs(lbl);};
 await talk([0],'start');
 await ev(()=>{const p=__fj.OREP[0];__fj.tp(p.x+1.4,p.z);__fj.cam.dist=6;__fj.cam.pitch=.5;});await W(1500);await pg.screenshot({path:'../e-ore.png'});
 for(const [x,z] of await ev(()=>__fj.OREP.map(p=>[p.x,p.z]))){await ev(([x,z])=>__fj.tp(x,z),[x,z]);await W(800);}
 await Qs('ore collected');
 await talk([0],'ore delivered');
 await ev(()=>__fj.Q.sea.b.push('hortdrache'));await W(900);await Qs('dragon beaten');
 await talk([0],'reward');
 await ev(()=>{__fj.ISLANDS.find(I=>I.id==='erz');const p=__fj.eitri.pos;__fj.tp(p.x+2,p.z+2);__fj.cam.dist=5;__fj.cam.pitch=.3;});await W(1500);await pg.screenshot({path:'../e-hammer.png'});
 await ev(()=>__fj.save());await pg.reload();await pg.waitForFunction(()=>window.__fj&&__fj.mode==='title',null,{timeout:120000});await pg.click('#bCont');await W(1500);
 console.log('reload',JSON.stringify(await ev(()=>({e:__fj.Q.erz,wpn:__fj.P.gear.weapon}))));
 console.log('ERRORS:',errs.join('|')||'none');await b.close();})();
