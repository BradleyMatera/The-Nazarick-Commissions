from pathlib import Path
w=Path(__file__).parent
p=w/'books.py';s=p.read_text(encoding='utf8').replace('from plain import plain_tip,tactic','from plain import plain_tip,tactic\nfrom page_notes import notes')
s=s.replace("f'<p>In chat, type <code>-book {num+1}</code> to equip these four spells.</p>'","f'<p><b>{E(notes[num][0])}.</b> {E(notes[num][1])}</p><p>In chat, type <code>-book {num+1}</code> to equip these four spells.</p>'")
p.write_text(s,encoding='utf8')
p=w/'wiki.py';s=p.read_text(encoding='utf8');at='    for i,(ss,ep,shot,alt,title,story,act) in enumerate(eras):'
s=s.replace(at,'''    gallery=[]
    for n in (1,5,10):
        ss,ep,shot,alt,title,_,_=eras[n];im=Image.open(work/'stills'/f'{ss}-{ep}-{shot}.jpg').convert('RGB');im.thumbnail((410,270));b=BytesIO();im.save(b,'JPEG',quality=85)
        gallery.append('<a href="#arc-'+str(n+1)+'"><img alt="'+E(alt,quote=True)+'" src="data:image/jpeg;base64,'+base64.b64encode(b.getvalue()).decode()+'"><b>Season '+str(ss)+'</b><span>'+E(title)+'</span></a>')
    out+='<div class="season-cards">'+''.join(gallery)+'</div>'
'''+at)
p.write_text(s,encoding='utf8')
p=w/'make.py';s=p.read_text(encoding='utf8');n="thumb=Image.open(root/'characters/WardCircuitB/4_stand.png').convert('RGB')";s=s.replace(n,"thumb=Image.open(work/'stills/1-13-3.jpg').convert('RGB')");s=s.replace("ww,hh=thumb.size;thumb=thumb.crop((int(.195*ww),int(.17*hh),int(.87*ww),int(.69*hh)))","thumb.thumbnail((720,450),Image.Resampling.LANCZOS)")
s=s.replace('alt="Carne Village in the playable map"','alt="Ainz in armor in the season one duel"').replace('></div><div class="quicklinks">','></div><p class="cover-credit">Anime still · Ainz in armor. <a href="https://overlord-anime.com/_season1/story.html?st=13">Season 1, episode 13</a>.</p><div class="quicklinks">')
p.write_text(s,encoding='utf8')
p=w/'style.css';s=p.read_text(encoding='utf8')+'''
.season-cards{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:12px;margin:18px 0}.season-cards a{display:block;background:#fffdf7;border:1px solid #d1d8c7;border-radius:5px;overflow:hidden;text-decoration:none}.season-cards img{width:100%;aspect-ratio:16/9;object-fit:cover;display:block}.season-cards span,.season-cards b{display:block;margin:4px 9px 8px}.season-cards b{font-size:13px;color:#675a38;margin-bottom:0}.chapter .cover-credit{font-size:13px;margin:.35rem 0;color:#536457}.season-cards span{line-height:1.25}@media(max-width:520px){.season-cards{grid-template-columns:1fr;gap:6px}.season-cards a{display:grid;grid-template-columns:97px 1fr;grid-template-rows:auto auto;align-items:center}.season-cards img{grid-row:span 2}.season-cards b,.season-cards span{margin:3px 8px}}
''';p.write_text(s,encoding='utf8')

