// Uso: node render.js SALIDA_DIR NOMBRE_PDF  -> genera NOMBRE_PDF (oficio, 1 página) y og.png; informa si el contenido no cabe
const {chromium}=require('playwright');const path=require('path');
(async()=>{const dir=path.resolve(process.argv[2]),pdf=process.argv[3];const f='file://'+dir+'/_render.html';
const b=await chromium.launch();let p=await b.newPage({viewport:{width:1100,height:1400}});const errs=[];p.on('pageerror',e=>errs.push(e.message));
await p.goto(f,{waitUntil:'networkidle'});
const sw=await (await b.newPage({viewport:{width:390,height:900}})).goto(f).then(()=>0);
await p.emulateMedia({media:'print'});await p.evaluate(()=>dispatchEvent(new Event('beforeprint')));await p.waitForTimeout(400);
const [h,H]=await p.evaluate(()=>[document.getElementById('sheet').scrollHeight,document.getElementById('sheet').clientHeight]);
await p.pdf({path:path.join(dir,pdf),width:'8.5in',height:'13in',printBackground:true,preferCSSPageSize:true});
await p.emulateMedia({media:'screen'});
const o=await b.newPage({viewport:{width:1200,height:630},deviceScaleFactor:1});await o.goto(f,{waitUntil:'networkidle'});
await o.addStyleTag({content:'.desk{padding:0!important}.sheet{max-width:none!important;box-shadow:none!important}.px{padding-inline:60px!important}.mast{padding-inline:60px!important}.acts{display:none}'});
await o.screenshot({path:path.join(dir,'og.png'),clip:{x:0,y:0,width:1200,height:630}});
const m=await b.newPage({viewport:{width:390,height:900}});await m.goto(f,{waitUntil:'networkidle'});const mw=await m.evaluate(()=>document.documentElement.scrollWidth);
console.log(JSON.stringify({cabe:h<=H,alto_contenido:h,alto_hoja:H,ancho_movil:mw,errores:errs}));await b.close()})();
