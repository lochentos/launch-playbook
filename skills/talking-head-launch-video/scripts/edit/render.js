const { chromium } = require('playwright'); const path=require('path'), fs=require('fs');
(async()=>{
  const [,,mode,...rest]=process.argv; const b=await chromium.launch();
  const p=await b.newPage({viewport:{width:1920,height:1080},deviceScaleFactor:1});
  p.on('pageerror',e=>console.log('ERR',e.message));
  await p.goto('file://'+path.resolve('scene.html')); await p.waitForFunction(()=>window.READY===true);
  const shot=async(k,file)=>{ await p.evaluate(k=>renderAt(k),k); await p.evaluate(()=>Promise.all([...document.images].map(i=>i.complete?null:i.decode().catch(()=>{})))); await p.screenshot({path:file,type:'jpeg',quality:93}); };
  if(mode==='stills'){ const out=rest[0]; fs.mkdirSync(out,{recursive:true}); for(const ks of rest.slice(1)){ const k=Math.round(parseFloat(ks)*30); await shot(k,`${out}/t${(k/30).toFixed(2)}.jpg`);} }
  else { const [s,e,out]=rest; fs.mkdirSync(out,{recursive:true}); for(let k=+s;k<+e;k++) await shot(k,`${out}/${String(k).padStart(5,'0')}.jpg`); }
  await b.close();
})();
