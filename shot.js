const {chromium}=require(process.env.HOME+'/.dev-browser/node_modules/playwright-core');
const U=process.argv[2];
(async()=>{const b=await chromium.launch({channel:'chrome'});
for(const [w,h,f] of [[1500,1000,'og.jpg'],[390,844,'sp.png']]){
const p=await b.newPage({viewport:{width:w,height:h},deviceScaleFactor:f==='og.jpg'?1:2});const er=[];p.on('pageerror',e=>er.push(e.message));
await p.goto(U);await p.waitForTimeout(1500);
console.log(w,await p.evaluate(()=>({ov:document.documentElement.scrollWidth>innerWidth,w:[...document.querySelectorAll('article')].map(a=>a.querySelector('[data-w]').textContent+a.querySelector('[data-d]').textContent)})),er);
if(f==='og.jpg')await p.screenshot({path:f,type:'jpeg',quality:82,clip:{x:0,y:0,width:1500,height:785}});else await p.screenshot({path:f,fullPage:false});
await p.close()}
await b.close()})();
