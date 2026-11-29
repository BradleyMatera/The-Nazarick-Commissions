"""Attach the live Warcraft skill films directly to the 44 existing character pages."""
from pathlib import Path
import json
import re
from collections import defaultdict
from officer_film_lessons import LESSONS
from bs4 import BeautifulSoup
def attach(s,manifest=None):
    manifest=manifest or Path(__file__).parent/'officer-film'/'guide-media'/'chapters.json'
    data=json.loads(manifest.read_text(encoding='utf8'))
    assert len(data)==44
    def tag(name,content=None,**attrs):
        el=s.new_tag(name,attrs=attrs)
        if content is not None:el.string=content
        return el
    style=tag('style');style.string="""
.officer-film{margin:1.3em 0;padding:1em;border:1px solid #69583b;border-radius:6px}
.officer-film video{display:block;width:100%;max-width:640px;background:#101318}
.officer-film label{display:block;margin:.75em 0 .35em}.officer-film select{max-width:100%;font:inherit}
.film-jump{display:inline-block;padding:.28em 0}.film-controls{display:flex;flex-wrap:wrap;align-items:center;gap:.6em;margin:.65em 0}
.officer-film button{font:inherit;padding:.25em .6em}.film-link-list{columns:2;column-width:13rem}
""";s.head.append(style)
    intro=tag('section',id='officer-cast-films',**{'class':'reader-lesson'})
    intro.append(tag('h2','Watch an officer use a skill'))
    intro.append(tag('p','Pick a name below to open that officer’s page. Each silent film starts with a short walk. Then the officer uses all 48 skills, one at a time, in Warcraft. You can skip straight to the spell you want to learn. The clips slow the action and skip the wait between casts. Check the skill card to see how soon you can use it again.'))
    intro.append(tag('p','Skill sets 4 through 6 are orders every officer can use. Watch who moves when you pick Escort Home or Return to Ainz. An officer can leave the picture when they return to Ainz. The other sets include the officer’s own techniques and quicker or slower ways to use them.'))
    intro.append(tag('p','For offline play, extract the whole Field Guide and Atlases ZIP. Keep the officer-films folder beside Commission Field Guide.html so the videos open from your computer.'))
    links=tag('ul',**{'class':'film-link-list'});intro.append(links)
    root=s.find(id='read-spell-icons');assert root is not None;root.insert_after(intro)
    opening=s.select_one('#start h1');assert opening is not None
    prompt=tag('p')
    prompt.append(tag('a','Watch an officer walk and cast a spell in Warcraft',href='#officer-cast-films'))
    opening.insert_after(prompt)
    ids={node['id']:node for node in s.select('[id]')}
    officer_pages={}
    for page in s.select('.character-page'):
        folios=defaultdict(set)
        for link in page.select('a[href^="#folio-"]'):
            match=re.fullmatch(r'#folio-(\d+)-(\d+)',link['href'])
            if match:folios[int(match[1])].add(int(match[2]))
        for officer,sets in folios.items():
            if officer and len(sets)==12:
                assert officer not in officer_pages
                officer_pages[officer]=page
    assert len(officer_pages)==44
    for key,info in data.items():
        a=int(key);chapters=info['chapters'];assert len(chapters)==49
        page=officer_pages[a]
        title=page.h1.get_text(' ',strip=True)
        panel=tag('section',id=f'officer-film-{a}',**{'class':'officer-film'})
        panel.append(tag('h2','Watch '+title+' in Warcraft'))
        panel.append(tag('p','Press Play to watch the walk and the casts in order. The green circle marks the officer you control. For a spell that needs a target, look for the footman nearby. Some skills affect the ground or the officer instead.'))
        panel.append(tag('p',LESSONS[a-1]))
        video=tag('video',poster='officer-films/'+Path(info['file']).with_suffix('.jpg').name,controls='',preload='none',playsinline='',width='640',height='432',**{'aria-label':title+' walking and casting all 48 skills'})
        src='officer-films/'+info['file'];video.append(tag('source',src=src,type='video/mp4'));panel.append(video)
        labelid=f'film-choice-{a}';panel.append(tag('label','Jump to a skill',**{'for':labelid}))
        controls=tag('div',**{'class':'film-controls'});panel.append(controls)
        select=tag('select',id=labelid)
        for n,(t,name) in enumerate(chapters):
            label='First, watch the walk' if n==0 else f'Set {(n-1)//4+1}, {"QWER"[(n-1)%4]} — {name}'
            select.append(tag('option',label,value=str(t)))
            if n:
                card=ids[f'folio-{a}-{(n-1)//4+1}-{(n-1)%4}']
                assert card and card['data-entry']==name,(a,n,name)
                card.append(tag('a','Watch this cast in Warcraft',href='#officer-film-'+key,**{'class':'film-jump','data-time':str(t)}))
        controls.append(select);controls.append(tag('button','Play from here',type='button',**{'class':'film-go'}))
        controls.append(tag('button','Half speed',type='button',**{'class':'film-speed','aria-pressed':'false'}))
        panel.append(tag('p','Pause during a swing to see which hand carries the weapon. Use Half speed to follow the weapon and the flash at the target. The name under the picture is the skill being cast.'))
        panel.append(tag('a','Open the video file',href=src))
        comparisons={9:('yuri','Compare Yuri’s gauntlet strike','Find the blue star above Yuri in the top row. In the bottom row, follow the glove toward the footman. The glove and the point of contact are easier to see.'),16:('gargantua','Compare the two camera distances','In the top row Gargantua’s shoulders run off the edge of the picture. In the bottom row, find both hands, then the footman. This wider view is the one used in his film.')}
        if a in comparisons:
            stem,heading,caption=comparisons[a]
            fig=tag('figure');pic='officer-films/'+stem+'-comparison.jpg'
            link=tag('a',href=pic);link.append(tag('img',src=pic,alt=heading,width='756',height='448',loading='lazy',style='max-width:100%;height:auto'));fig.append(link)
            fig.append(tag('figcaption',caption));panel.append(fig)
        (page.select_one('figure.unit-button-portrait') or page.h1).insert_after(panel)
        li=tag('li');li.append(tag('a',title,href='#officer-film-'+key));links.append(li)
    js=tag('script');js.string=r"""
(function(){
  function cue(panel,value,play){
    var video=panel.querySelector('video');
    function seek(){
      video.currentTime=Number(value);
      if(play){var p=video.play();if(p)p.catch(function(){});}
    }
    if(video.readyState){seek();}else{video.addEventListener('loadedmetadata',seek,{once:true});video.load();}
  }
  document.addEventListener('click',function(event){
    var jump=event.target.closest('.film-jump');
    if(jump){
      var panel=document.getElementById(jump.hash.slice(1));
      panel.querySelector('select').value=jump.dataset.time;
      cue(panel,jump.dataset.time,true);return;
    }
    var panel=event.target.closest('.officer-film');
    if(!panel)return;
    var video=panel.querySelector('video');
    if(event.target.closest('.film-go'))cue(panel,panel.querySelector('select').value,true);
    var speed=event.target.closest('.film-speed');
    if(speed){var slow=video.playbackRate!==.5;video.playbackRate=slow ? 0.5 : 1;speed.setAttribute('aria-pressed',String(slow));speed.textContent=slow?'Original film speed':'Half speed';}
  });
  window.addEventListener('hashchange',function(){
    document.querySelectorAll('.character-page[hidden] video').forEach(function(video){video.pause();});
  });
})();
""";s.body.append(js)
