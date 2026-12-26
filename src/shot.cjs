const p=require('/home/amichai/arabic-book/node_modules/puppeteer');(async()=>{const b=await p.launch({args:['--no-sandbox']});const u=process.argv[2];
for(const [n,w,h,m] of [['m',390,844,true],['d',1280,900,false]]){const g=await b.newPage();g.on('pageerror',e=>console.log('ERR',e.message));g.on('requestfailed',r=>console.log('FAIL',r.url()));await g.setViewport({width:w,height:h,isMobile:m,hasTouch:m,deviceScaleFactor:1});await g.goto(u,{waitUntil:'networkidle0'});await new Promise(r=>setTimeout(r,500));
console.log(n,await g.evaluate(()=>[document.documentElement.scrollWidth-innerWidth,document.body.scrollHeight]));await g.screenshot({path:`/tmp/yuchsin/${n}.png`,fullPage:true});
await g.evaluate(()=>document.querySelectorAll('details').forEach(d=>d.open=true));await new Promise(r=>setTimeout(r,400));await g.screenshot({path:`/tmp/yuchsin/${n}-open.png`,fullPage:true});
await g.evaluate(()=>document.querySelector('[data-p=par] .hit').dispatchEvent(new MouseEvent('click',{bubbles:true})));console.log(await g.evaluate(()=>pi.innerText.slice(0,40)))}
await b.close()})()
