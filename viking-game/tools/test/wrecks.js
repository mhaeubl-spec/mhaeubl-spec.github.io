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
 const list=await pg.evaluate(()=>{const out=[],gH=__fj.groundH||((x,z)=>0);
   const ships=[['raider',__fj.raiderShip],...__fj.ISLANDS.filter(I=>I.shipObj).map(I=>[I.id,I.shipObj])];
   for(const [id,s] of ships){let worst=-9,where=null;s.updateMatrixWorld(true);
     for(let z=-5.4;z<=5.4;z+=.6)for(let x=-1.6;x<=1.6;x+=.8){const k=1-(x/1.8)**2-(z/5.4)**2;if(k<0)continue;
       const v=new THREE.Vector3(x,0,z).applyMatrix4(s.matrixWorld),bottom=v.y-1.25*Math.sqrt(k)*.9,g=__fj.gH(v.x,v.z),d=g-bottom;if(d>worst){worst=d;where=[+v.x.toFixed(1),+v.z.toFixed(1),+z.toFixed(1)];}}
     out.push({id,pos:[+s.position.x.toFixed(1),+s.position.y.toFixed(2),+s.position.z.toFixed(1)],intrusion:+worst.toFixed(2),where});}
   return out;});
 console.log(JSON.stringify(list));
 for(const sh of list){await pg.evaluate(([x,z])=>{let p={x,z};for(let k=0;k<60;k++){const a=k*.7,r=7+k*.1,tx=x+Math.cos(a)*r,tz=z+Math.sin(a)*r;if(__fj.gH(tx,tz)>.3){p={x:tx,z:tz};break;}}
     __fj.tp(p.x,p.z);__fj.cam.yaw=Math.atan2(x-p.x,z-p.z)+Math.PI;__fj.cam.pitch=.35;__fj.cam.dist=12;for(const e of __fj.enemies)e.stun=999;},[sh.pos[0],sh.pos[2]]);
   await pg.waitForTimeout(3000);await pg.screenshot({path:`../ship-${sh.id}.png`});}
 console.log('ERRORS:',errs.join('|')||'none');await b.close();})();
