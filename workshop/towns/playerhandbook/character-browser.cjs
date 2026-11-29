const {chromium}=require('C:/Users/bradm/AppData/Local/npm-cache/_npx/420ff84f11983ee5/node_modules/playwright');
const fs=require('node:fs');const {pathToFileURL}=require('node:url');
(async()=>{const b=await chromium.launch({executablePath:'C:/Program Files/Google/Chrome/Application/chrome.exe',headless:true});try{const page=await b.newPage({viewport:{width:1366,height:900}});const errors=[];page.on('pageerror',e=>errors.push(String(e)));const url=pathToFileURL(process.argv[2]).href;
await page.goto(url);await page.locator('#start:visible').waitFor();const ck=(x,m)=>{if(!x)throw Error(m)};async function hash(id){await page.evaluate(k=>location.hash=k,id);await page.locator('#'+id+':visible').first().waitFor()}
await hash('first-screen-photo');await page.locator('#first-screen-photo img').evaluate(n=>n.decode());await hash('screen-walk');ck(await page.locator('#screen-walk .sight').count()===5,'marked buttons');await page.locator('#guardian-picture-1 img').evaluate(n=>n.decode());
for (const [id,count] of [['first-watch',2],['first-fight',2],['first-cocytus-spells',1]]) {
  await hash(id);
  const photos=page.locator('#'+id+' figure img');
  ck(await photos.count()===count,'screenshots for '+id);
  await photos.evaluateAll(imgs=>Promise.all(imgs.map(img=>img.decode())));
}
await page.setViewportSize({width:390,height:844});
await hash('first-fight');
ck(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth+2),'spell lesson fits phone');
await page.setViewportSize({width:1366,height:900});
await hash('read-spell-icons');const fireLink=page.locator('#read-spell-icons a').first();await fireLink.click();await page.locator('#folio-0-11-0:visible').waitFor();ck(await page.locator('#folio-0-11-0 .spell-icon').evaluate(el=>getComputedStyle(el).backgroundImage.startsWith('url(')),'game art visible');
await hash('character-wiki');await page.locator('#char-query').fill('Brita');ck(await page.locator('.who-list li:visible').count()===1,'directory filter');await page.locator('.who-list li:visible a').click();await page.locator('#character-brita:visible img').first().evaluate(n=>n.decode());ck((await page.locator('#character-brita').innerText()).includes('nearest valid foe'),'auto aim');
await hash('character-albedo');await page.locator('#character-albedo').getByRole('link',{name:'Read this skill’s full game card.'}).first().click();ck(await page.locator('#folio-1-1-0').isVisible(),'officer deep link');
await hash('character-wiki');await page.locator('#char-query').fill('pear grafter');const worker=page.locator('.who-list li:visible a').first();const workerHash=await worker.getAttribute('href');await worker.click();await page.locator(workerHash).waitFor({state:'visible'});ck(await page.locator('.character-page:visible').count()===1,'local worker page');
await hash('start');await page.setViewportSize({width:390,height:844});await hash('guardian-picture-4');ck(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth+2),'phone overflow');await page.screenshot({path:'wiki-phone-proof.png'});
await page.evaluate(()=>location.hash='find=Albedo');await page.locator('#hits a').first().waitFor();const first=await page.locator('#hits a').first().getAttribute('href');console.log('search',first);await page.locator('#hits a').first().click();ck(await page.locator('#character-albedo').isVisible(),'name search profile');ck(!errors.length,errors.join('\n'));console.log('Passed offline desktop and phone navigation, pictures, filters, resident practice, search and spell links.');}finally{await b.close()}})().catch(e=>{console.error(e);process.exit(1)})

