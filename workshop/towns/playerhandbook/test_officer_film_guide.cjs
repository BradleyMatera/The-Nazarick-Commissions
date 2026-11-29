const { chromium }=require('C:/Users/bradm/AppData/Local/npm-cache/_npx/420ff84f11983ee5/node_modules/playwright');
const {pathToFileURL}=require('node:url');
const fs=require('node:fs'),path=require('node:path');
(async()=>{
  const file=path.resolve(process.argv[2]),url=pathToFileURL(file).href;
  const browser=await chromium.launch({executablePath:'C:/Program Files/Google/Chrome/Application/chrome.exe',headless:true});
  try{
    const page=await browser.newPage({viewport:{width:1280,height:800}});
    await page.goto(url+'#officer-cast-films');
    if(await page.locator('.officer-film video').count()!==44||await page.locator('.film-jump').count()!==2112)throw Error('Missing film routes');
    await page.locator('#officer-cast-films').waitFor({state:'visible'});
    const indexLinks=page.locator('#officer-cast-films a');
    if(await indexLinks.count()!==44)throw Error('Index does not list every officer');
    await indexLinks.filter({hasText:'Cocytus'}).click();
    await page.locator('#officer-film-4').waitFor({state:'visible'});
    const sources=await page.locator('.officer-film source').evaluateAll(nodes=>nodes.map(n=>n.getAttribute('src')));
    if(new Set(sources).size!==44||sources.some(n=>!fs.existsSync(path.join(path.dirname(file),n))))throw Error('Missing local media');
    for(const [a,set,slot] of [[4,1,1],[12,1,2],[31,12,3],[44,5,2]]){
      await page.evaluate(hash=>location.hash=hash,'folio-'+a+'-'+set+'-'+slot);
      const jump=page.locator('#folio-'+a+'-'+set+'-'+slot+' .film-jump');
      await jump.waitFor({state:'visible'});
      const wanted=Number(await jump.getAttribute('data-time'));
      await jump.click();
      const panel=page.locator('#officer-film-'+a);
      await panel.waitFor({state:'visible'});
      await page.waitForFunction(([id,t])=>{const v=document.querySelector('#officer-film-'+id+' video');return !v.error&&v.readyState>=2&&v.currentTime>=t-.12&&v.currentTime<t+3&&v.videoWidth>0;},[a,wanted]);
      await panel.locator('.film-speed').click();
      if(await panel.locator('video').evaluate(v=>v.playbackRate)!==.5)throw Error('Half speed failed');
      await panel.locator('select').selectOption({index:0});await panel.locator('.film-go').click();
      await page.waitForFunction(id=>{const v=document.querySelector('#officer-film-'+id+' video');return !v.paused&&v.currentTime<2;},a);
    }
    await page.setViewportSize({width:390,height:844});
    await page.goto(url+'#officer-film-12');
    const w=await page.locator('#officer-film-12 video').boundingBox();
    if(!w||w.width>390||w.height<135)throw Error('Mobile player does not fit');
    console.log('Verified 44 local films, 2,112 jumps, playback and seeking, half speed, and a 390px mobile viewport.');
  }finally{await browser.close()}
})().catch(e=>{console.error(e);process.exit(1)});
