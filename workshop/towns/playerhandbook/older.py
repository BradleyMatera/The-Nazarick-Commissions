from source import BS,Tag
import re
def simplify(s):
    rules={
        'Local confidence bonus':'People here tend to trust these officers',
        'Local confidence penalty':'People here tend to fear these officers',
        'Relief charter':'If you choose to help',
        'Forced levy':'If you demand supplies',
        'Officer':'Officer you send',
        'Aid reception':'When you send help',
        'Levy reception':'When you demand supplies',
        'Anime-linked theater':'Place shown in the anime',
        'Original frontier theater':'Frontier area built for this map',
        'Interdiction. an escort guard fights harder; forced levies yield an extra auxiliary.':'Stops the enemy. An escort guard fights harder. A forced levy brings one extra fighter.',
        'Quick trial':'Quick test'
    }
    for tag in s.select('dt,th,p.meta,td'):
        if not tag.string:continue
        t=str(tag.string)
        for old,new in rules.items():
            if t==old or (old.endswith('theater') and old in t):t=t.replace(old,new)
        if t!=str(tag.string):tag.string.replace_with(t)
    role={
        'Bodyguard':'Protects a friend','Scout':'Checks the road ahead','Quartermaster':'Manages supplies','Drillmaster':'Trains troops',
        'Interdiction':'Stops enemies from getting through','Field medicine':'Treats injuries','Envoy':'Speaks for Ainz',
    }
    for tr in s.find(id='roster').find_next('table').select('tbody tr'):
        spec=tr.select('td')[-1];t=spec.get_text(' ',strip=True)
        if '. ' in t:
            word,desc=t.split('. ',1)
            desc=desc.replace('an extra auxiliary','one extra fighter').replace('auxiliaries','extra troops').replace('convoy deliveries','supply wagons').replace('enlists','recruits').replace('under a relief charter','when sent to help').replace('with a ward','with a shield').replace('goodwill','trust').replace('; ','. ')
            spec.string=(role.get(word,word)+'. '+desc[0].upper()+desc[1:])
    for tag in list(s.select('#sanctum p,#sanctum small,#sanctum figcaption')):
        t=tag.get_text(' ',strip=True)
        if t.startswith('Rig:'):
            m=re.match(r'Rig: (.+?)\. Native living mesh: ([\d,]+) triangles\. Fitted living mesh: ([\d,]+) triangles at maximum detail\. Native bones: ([\d,]+)\.',t)
            if m:tag.string=f'This character moves on the {m[1]} model’s frame. It has {m[4]} moving joints. The original body used {m[2]} small triangles. The new body uses {m[3]} at its highest detail.'
        elif tag.string and 'living mesh triangles at maximum detail' in t:
            tag.string=t.replace(' living mesh triangles at maximum detail',' small triangles make up the body at its highest detail').replace(' rig ·',' movement frame ·').replace(' bones',' moving joints')
        elif tag.string and 'first pair of arts use the fitted cast movements' in t:
            tag.string=t.replace('The first pair of arts use the fitted cast movements. The remaining arts are available from the officer’s spell pages.','The first two skills have their own casting moves. Open the officer’s spellbook to try the other skills.')

