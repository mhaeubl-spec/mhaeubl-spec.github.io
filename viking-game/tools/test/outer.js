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
 console.log(JSON.stringify(await pg.evaluate(()=>__fj.ISLANDS.slice(5).map(I=>({id:I.id,yard:[I.yard.x|0,I.yard.z|0],chest:[I.chest.x|0,I.chest.z|0],spawns:I.spawns.map(s=>s.type).join(','),castle:!!I.castle,coves:(I.coves||[]).map(c=>c.kind+':'+c.spots.length).join(' '),beacon:!!I.beacon,ship:!!I.ship,vil:!!I.vil})))));
 await pg.evaluate(()=>{__fj.launch();__fj.P.maxHp=99999;__fj.P.hp=99999;});
 const shots=[['saebel','chest',0.5,14],['schaedel','chest',0.4,16],['burg','castle',0.45,30],['burg','yard',0.25,14],['funkel','cove0',0.5,12],['funkel','cove2',0.5,14],['ulfsvik','vil',0.5,24]];
 for(const [id,what,pitch,dist] of shots){
   await pg.evaluate(([id,what,pitch,dist])=>{const I=__fj.ISLANDS.find(I=>I.id===id);let p=I.yard,yaw=Math.atan2(I.dx,I.dz)+Math.PI;
     if(what==='chest'){p=I.chest;yaw=Math.atan2(I.chest.x-I.x,I.chest.z-I.z);}
     if(what==='castle'){p={x:I.castle.x+I.dx*14,z:I.castle.z+I.dz*14};yaw=Math.atan2(I.dx,I.dz);}
     if(what==='yard'){p=I.yard;yaw=Math.atan2(I.dx,I.dz)+.5;}
     if(what.startsWith('cove')){const c=I.coves[+what[4]]||I.coves[0];p={x:c.x+Math.sin(c.face||0)*2,z:c.z};yaw=Math.atan2(c.x-I.x,c.z-I.z);}
     if(what==='vil'){p=I.vil;yaw=Math.atan2(I.dx,I.dz);}
     for(const e of __fj.enemies)if(Math.hypot(e.m.g.position.x-p.x,e.m.g.position.z-p.z)<12)e.stun=999;
     __fj.tp(p.x,p.z);__fj.cam.yaw=yaw;__fj.cam.pitch=pitch;__fj.cam.dist=dist;},[id,what,pitch,dist]);
   await pg.waitForTimeout(3500);await pg.screenshot({path:`../o-${id}-${what}.png`});}
 console.log('ERRORS:',errs.join('|')||'none');await b.close();})();
