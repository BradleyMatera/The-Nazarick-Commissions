from grip_verify import *
from province_album import Image,ImageOps,ImageDraw,font,small,img,escape
from collections import defaultdict
from io import BytesIO
from base64 import b64encode
def clean(s):return s.replace(bytes.fromhex('c3a2e282ace284a2').decode(),'’')
def label(raw):return clean(name(raw))
def crop_frame(file):
    with Image.open(file) as im:return im.convert('RGB').crop((289,151,597,360))
def photos(raw,row):
    pics=[crop_frame(p) for p in row['photos']]
    tiles=Image.new('RGB',(690,364),'#17232c');d=ImageDraw.Draw(tiles)
    for j,p in enumerate(pics):
        x=j%3*230;y=j//3*182;tiles.paste(ImageOps.fit(p,(228,156)),(x,y))
        d.text((x+6,y+158),('Front','Walking','Attack','Cast I','Cast II','Reverse')[j],font=font,fill='#f3e6ca')
    return tiles
def contact(raws,proof,cols=4,width=220,height=150):
    out=Image.new('RGB',(cols*width,((len(raws)+cols-1)//cols)*(height+28)),'#17232c');d=ImageDraw.Draw(out)
    for j,raw in enumerate(raws):
        x=j%cols*width;y=j//cols*(height+28);sh=proof[raw]['photos']
        out.paste(ImageOps.fit(crop_frame(sh[0 if j%3==0 else 5 if j%3==1 else 2]),(width-2,height)),(x,y))
        s=label(raw)
        while d.textlength(s,font=font)>width-8:s=s[:-2]+'…'
        d.text((x+4,y+height+2),s,font=font,fill='#f3e6ca')
    return out
def document():
    proof=json.loads((G/'playtest.json').read_text());assert set(proof)==set(roster)
    text=clean((P/'guide.html').read_text(encoding='utf8')).replace('181 gallery entries','183 gallery entries')
    shots={};strips={}
    for raw,row in proof.items():
        d=json.loads((G/(raw+'.json')).read_text());plate=photos(raw,row)
        shots[raw]=img(plate)
        what={'gauntlet':'Articulated knuckle plates on both hands','paperseal':'Three prayer slips','insectshield':'Segmented insect shield','fourblade':'Four independent blades on two pairs of arms','rifle':'Runecraft rifle with trigger grip and fore-end','sevenstaff':'Seven-headed Staff of Ainz Ooal Gown','ginnungagap':'Double-bladed Ginnungagap','twin':'Paired blades','frostblade':'Frost Pain','greatsword':'Two-handed sword' if 'support' in d else 'Heavy sword','bow':'Bow with a string drawn by the opposite hand','shield':'Sword and gripped shield','bloodlance':'Spuit Lance'}.get(d['gear'],d['gear'].capitalize())
        if raw=='NZMM':what='Paired black greatswords'
        if raw=='tU17':what='Kilineiram'
        strips[raw]='<figure><img loading="lazy" style="max-width:100%;height:auto" width="690" src="'+shots[raw]+'" alt="'+escape(label(raw))+' in six Warcraft III poses"><figcaption>'+escape(what)+' · '+('Both arms follow the weapon through idle, walk, attack and both special casts.' if 'support' in d else 'Front, reverse, movement, attack and two action poses.')+'</figcaption></figure>'
    byname={escape(label(raw)):raw for raw in roster}
    found=set()
    def rewrite(m):
        raw=byname.get(m[1])
        if not raw:return m[0]
        fragment=m[2]
        if '<figure>' not in fragment:return m[0]
        found.add(raw)
        fragment=re.sub(r'<figure>.*?</figure>',lambda _:strips[raw],fragment,count=1,flags=re.S)
        # Updated LOD0 triangle counts, excluding the donor's corpse and skeletal variants.
        d=json.loads((G/(raw+'.json')).read_text());stats=db[d['rig']]['geo'];geo=list(entries(dict(chunks((models/(raw+'.mdx')).read_bytes()))[b'GEOS']));count=0
        for j,g in enumerate(geo):
            if j<len(stats):
                gr=stats[j]
                if gr['lod'] or any(k in gr['name'].lower().split(':')[-1] for k in ('organs','skeleton_geo','corpse','death_geo')):continue
            elif (j-len(stats))%4:continue
            count+=part(g,b'PVTX','<u2',1).size//3
        fragment=re.sub(r'[\d,]+ living mesh triangles at maximum detail',format(count,',')+' living mesh triangles at maximum detail',fragment)
        fragment=re.sub(r'Fitted living mesh: [\d,]+ triangles',f'Fitted living mesh: {count:,} triangles',fragment)
        return '<details><summary>'+m[1]+'</summary>'+fragment+'</details>'
    text=re.sub(r'<details><summary>([^<]*)</summary>((?:(?!<details>|</details>).)*)</details>',rewrite,text,flags=re.S)
    feature=['N001','EM03','tU09','NZMM','E003','U000','EM00','EM05','N000','tU07','tU17','NZ15']
    plate=contact(feature,proof,3,286,187);plate.save(G/'Weapon fittings.jpg',quality=94)
    featured=['NZMM','tU09','tU10','tU16','tU17','tU18','tU19','tU20','NZ15','NZ16','NZ11','NZ18','NZ19','NZ24','tU12','nzB2','nzD1','nzD8','nzB8','nzB9']
    from province_album import evidence_rows,crop as original_crop
    original=evidence_rows();newplate=Image.new('RGB',(920,5*210),'#17232c');draw=ImageDraw.Draw(newplate)
    for jj,raw in enumerate(featured):
        picture=crop_frame(proof[raw]['photos'][0]) if raw in proof else original_crop(original[raw][2][0])
        x=jj%4*230;y=jj//4*210;newplate.paste(ImageOps.fit(picture,(228,182)),(x,y))
        draw.text((x+4,y+184),label(raw),font=small,fill='#f3e6ca')
    newplate.save(G/'New World cast.jpg',quality=93)
    text=re.sub(r'src="data:image/jpeg;base64,[^"]+" alt="Twenty actors photographed in Warcraft III"',lambda m:'src="'+img(newplate)+'" alt="Twenty actors photographed in Warcraft III"',text,count=1)
    household=['N000']+list(PAT)+['E005']
    rosterplate=Image.new('RGB',(5*250,6*215),'#17232c');dr=ImageDraw.Draw(rosterplate)
    for n,raw in enumerate(household):
        if raw in proof:thumb=crop_frame(proof[raw]['photos'][0])
        else:
            frame=(2 if raw=='H000' else n)*2
            thumb=original_crop(C/('HouseholdFinish' if raw=='H000' else 'HouseholdDress')/(str(frame)+'_stand.png'))
        x=n%5*250;y=n//5*215;rosterplate.paste(ImageOps.fit(thumb,(248,183)),(x,y))
        dr.text((x+5,y+186),label(raw),font=font,fill='#f3e6ca')
    rosterplate.save(G/'Household lineup.jpg',quality=93)
    text=re.sub(r'src="data:image/jpeg;base64,[^"]+" alt="The 26 named officers and the Nazarick Maid, photographed in game\."',lambda m:'src="'+img(rosterplate)+'" alt="The 26 named officers and the Nazarick Maid, photographed in game."',text,count=1)
    cocytus=photos('N001',proof['N001']);cocytus.save(G/'Model comparison.jpg',quality=93)
    text=re.sub(r'src="data:image/jpeg;base64,[^"]+" alt="Cocytus in the Sanctum model gallery\."',lambda m:'src="'+img(cocytus)+'" alt="Cocytus in six in-game fitting tests."',text,count=1)
    text=text.replace('Cocytus in the Sanctum model gallery.</figcaption>','Cocytus in six in-game fitting tests.</figcaption>')
    for n in range(0,len(roster),24):contact(list(roster)[n:n+24],proof,6,196,145).save(G/f'review-{n}.jpg',quality=91)
    extra=''.join('<details><summary>'+escape(label(raw))+'</summary>'+strips[raw]+'</details>' for raw in roster if raw not in found)
    section='''<h3 id="weapon-fitting">Weapon fitting room</h3><p>Enter the Sovereign Sanctum as Ainz. Choose a character in the summoning register and open <strong>Model gallery</strong>. Press <strong>Grip view</strong> for a close side angle, then <strong>Rotate</strong>, <strong>Attack</strong>, <strong>Cast I</strong> or <strong>Cast II</strong>. <strong>Full view</strong> restores the original frame. <strong>Back</strong> dismisses the specimen. The Crucible also offers a target for live spell practice.</p><p>146 equipment fittings were photographed in Warcraft III. For a particular actor, open their entry under Model gallery or New World cast. Bows carry a moving string, shields have handles behind their faces, and Shizu supports her rifle at its fore-end. The four-handed Cocytus carries four separate blades.</p>'''
    section+='<img style="max-width:100%;height:auto" width="858" src="'+img(plate)+'" alt="Twelve close-ups of weapon fittings in Warcraft III">'+extra
    section+='''<details><summary>Custom map references</summary><p>Angel Arena Allstars offers a large selectable roster and duels. DBZ Tribute combines saga play with an arena. Life of a Peasant gives city residents professions and explains roles through F9. In this map, use the Sanctum for repeatable practice, the encounter menu for seasons 1–3, and the district register to find a resident and their actions.</p><p><a href="https://wc3maps.com/map/338968">Angel Arena Allstars</a> · <a href="https://wc3maps.com/map/362441/DBZ_Tribute_Elite_v2.0">DBZ Tribute Elite</a> · <a href="https://wc3maps.com/map/95600">Life of a Peasant Reforged</a></p></details>'''
    survey=json.loads((G/'local-map-study.json').read_text(encoding='utf8'))
    section+='<details><summary>Editor notes from the '+str(len(survey))+' local maps</summary><p>Angel Arena Allstars 2.2.1b uses camera, region and dialog calls on a 192 × 160 terrain. DBZ Tribute Elite 2.3.1t uses those calls on a 352 × 352 terrain. Loap Medieval Times v8.5 uses quests and dialogs on a 160 × 160 terrain. In Nazarick, the gallery changes the camera in a single room, while the encounter menu and dispatch buildings reuse the same 480 × 480 world. Reusing those places lets you replay a scene and return to your campaign.</p><p>Counts below cover model and texture paths exposed by each archive. A dash means the survey could not identify any named paths of that type. The survey was taken before installing the new fittings.</p><table><thead><tr><th>Map</th><th>Terrain cells</th><th>Named models</th><th>Named textures</th></tr></thead><tbody>'
    for record in survey:
        cells=record.get('terrainCells',[])
        section+='<tr><td>'+escape(Path(record['file']).name)+'</td><td>'+' × '.join(map(str,cells))+'</td><td>'+str(record.get('namedModels') or '—')+'</td><td>'+str(record.get('namedTextures') or '—')+'</td></tr>'
    section+='</tbody></table></details>'
    text=text.replace('<a href="#province-gallery">New World cast</a>','<a href="#province-gallery">New World cast</a><a href="#weapon-fitting">Weapon fitting room</a>',1)
    text=text.replace('<h3 id="province-gallery">',section+'<h3 id="province-gallery">',1)
    assert all('<summary>'+escape(label(raw))+'</summary>' in text for raw in roster)
    (G/'guide.html').write_text(text,encoding='utf8')
    print(len(found),'existing photo strips updated;',len(proof)-len(found),'additional strips;',len(text),'guide bytes.')
if __name__=='__main__':document()

