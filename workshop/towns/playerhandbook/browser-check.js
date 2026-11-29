async page=>{
 const issues=[];page.on('pageerror',err=>issues.push(err.message));
 await page.goto('http://127.0.0.1:17926/');
 const check=(v,s)=>{if(!v)throw Error(s);};
 await page.getByRole('link',{name:'Explore the Overlord wiki',exact:true}).click();
 check(await page.getByRole('heading',{name:'What is Overlord?',exact:true}).isVisible(),'lore navigation');
 await page.getByRole('link',{name:'The anime in pictures',exact:true}).click();
 await page.locator('#arc-6 > summary').click();
 await page.locator('#arc-6 img').scrollIntoViewIfNeeded();
 await page.locator('#arc-6 img').evaluate(im=>im.decode());
 check(await page.locator('#arc-6 img').evaluate(im=>im.naturalWidth>250),'missing anime still');
 await page.locator('#arc-6').getByRole('link',{name:'Read its goal and choices.'}).click();
 check(await page.locator('#episode-6').evaluate(n=>n.open),'in-game episode from wiki');
 const search=async q=>{await page.getByRole('searchbox').fill(q);await page.getByRole('button',{name:'Search',exact:true}).click();await page.locator('#results:visible .hit').first().waitFor();};
 await search('Grasp Heart');
 let r=page.locator('#hits a').filter({has:page.getByText('Grasp Heart',{exact:true})}).first();
 await r.click();check(await page.locator('#folio-0-1-0').isVisible(),'spell result');
 check(await page.locator('#folio-0-1-0').innerText().then(s=>s.includes('5 seconds')),'spell cooldown');
 await page.goBack();await page.locator('#results:visible').waitFor();
 await search("Bodyguard's Oath");
 await page.locator('#hits .hit').first().click();
 check(await page.locator('#officer-1').evaluate(n=>n.open),'officer nested match');
 await search('East Croft Gate');
 const carne=page.locator('#hits a').filter({hasText:'4. Carne'}).first();
 await carne.click();check(await page.locator('#town-4').evaluate(n=>n.open),'town result');
 await search('-resetanime');
 check(await page.locator('#hits').innerText().then(s=>s.includes('reset')),'reset search');
 await search('Lupusregina');let before=await page.locator('#hits .hit').count();if(await page.locator('#more').isVisible()){await page.locator('#more').click();check(await page.locator('#hits .hit').count()>before,'result paging');}
 await page.getByRole('searchbox').fill('xxxzyynotaword');await page.getByRole('button',{name:'Search',exact:true}).click();
 await page.getByText('No matches.',{exact:false}).waitFor();
 await page.setViewportSize({width:390,height:844});
 await page.getByRole('button',{name:'Chapters'}).click();
 await page.getByRole('navigation',{name:'Guide chapters'}).getByRole('link',{name:'Send a guardian in pictures'}).click();
 const screen=await page.locator('#screen-walk img').first().evaluate(async x=>{await x.decode();return x.naturalWidth;});check(screen>500,'tutorial image');
 for(const id of ['start','story','towns','officers','command-list','controls','lore','places-wiki','regions','anime-wiki','trade','residents','help','gallery']){
  await page.evaluate(key=>location.hash=key,id);
  await page.locator('#'+id+':visible').waitFor();
  const sizes=await page.evaluate(()=>[document.documentElement.scrollWidth,innerWidth]);
  check(sizes[0]<=sizes[1]+2,'overflow '+id+' '+sizes);
 }
 await page.evaluate(()=>location.hash='region-1');
 check(await page.locator('#region-1').evaluate(n=>n.open),'district deep link');
 await page.getByRole('searchbox').fill('Brita');await page.getByRole('searchbox').press('Enter');await page.locator('#results:visible .hit').first().waitFor();
 check(!(await page.locator('#hits').innerText()).includes('undefined'),'mobile search');
 await page.setViewportSize({width:1440,height:900});await page.evaluate(()=>location.hash='start');
 check(!issues.length,'JavaScript errors '+issues.join(' / '));
 return 'Desktop and phone workflows passed, including source still, nested search, district links, the reset directory, paging, back, and empty results.';
}
