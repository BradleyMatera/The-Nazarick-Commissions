from sanctum_art import *
import io
CX,CY=-27392,-27392
extras=[
 ('Ramposa III','tU38','Re-Estize monarch','AHad'),('Zanac Valleon Igana Ryle Vaiself','tU20','Royal succession','AHad'),('Barbro Andrean Ield Ryle Vaiself','tU32','Royal vanguard','AHtb'),('Marquis Raeven','tU37','Royal strategist','AHad'),('Marquis Boullope','tU31','Royal cavalry commander','AHav'),
 ('Zero','tU19','Six Arms brawler','AOcr'),('Succulent','tU10','Six Arms illusionist','AOmi'),('Edstrom','tU29','Six Arms blade dancer','AOww'),('Davernoch','nzD3','Six Arms elder lich','AUfn'),('Peshurian','tU15','Six Arms swordsman','AOcr'),('Malmvist','tU32','Six Arms fencer','AEev'),('Cocco Doll','tU24','Eight Fingers broker','AIhe'),
 ('Iguva 41','nzD3','Great Lake undead commander','AUfn'),('Iguva reanimated lizardman','NZ15','Great Lake undead infantry','Adef'),('Zenberu tribe warrior','NZ14','Dragon Tusk spear fighter','Acri'),('Red Eye priest','NZ16','Wetland healer','Ahea'),('Rororo','NZ13','Zaryusu’s hydra','Awar'),
 ('Goblin strategist','tU02','Carne general staff','Awar'),('Goblin heavy infantry','tU55','Carne shield line','Adef'),('Goblin paladin','tU56','Carne paladin corps','Ahea'),('Goblin cavalry','tU52','Carne flanking cavalry','Acri'),('Goblin beast rider','tU53','Carne wolf rider','Aens'),('Goblin bombardment mage','tU57','Carne fire support','Afbk'),('Goblin assassin','tU48','Carne ambush unit','Apiv'),('Redcap bodyguard','tU50','Enri’s honor guard','Acri'),('Goblin longbow corps','nzDE','Carne missile line','AEar'),
 ('Imperial heavy knight','tU13','Baharuth heavy cavalry','Adef'),('Re-Estize levy','hfoo','Kingdom conscript','Adef'),('Sunlight Scripture caster','tU22','Theocracy summoner','Ahea'),('Archangel Flame','nzD9','Scripture angel','Acri'),('Principality Observation','nzD9','Scripture observer','Atru'),('Gazef’s warrior troop','tU32','Carne rescue squad','Adef'),
 ('Dyudyun','NZ31','Goblin lieutenant','Acri'),('Londes Di Gelanpo','tU04','E-Rantel gate captain','Adef'),('Go Gin training ogre','tU39','Forest training beast','Awar')]
# The arena champion is introduced later. Exclude him from this early-season catalog.
extras=extras[:-1]
def produce():
 units=parse((out/'war3map.w3u').read_bytes());by={b:v for v in units[1] for a,b,m in [v]};wts=base('war3map.wts').decode(errors='ignore').replace('\r','');stringbank={int(a):b.strip() for a,b in re.findall(r'STRING (\d+)\n[^{}]*\{\n(.*?)\n\}',wts,re.S)}
 def val(row,key,default=''):
  v=next((f[4] for f in row[2] if f[0]==key),default)
  return stringbank.get(int(v[8:]),v) if isinstance(v,str) and v.startswith('TRIGSTR_') else v
 book=[];workers=json.loads((C/'workers.json').read_text())
 def rec(raw,name,group,note,city=0):
  row=by.get(raw,('',raw,[]));ico=val(row,'uico','Sanctum\\'+shells[group]+'.blp')
  book.append(dict(raw=raw,name=name,group=group,note=note,icon=ico,city=city))
 rec('U000','Ainz Ooal Gown',1,'Sovereign replica. The original Ainz holds the gate seal.')
 for v in rows+workers:
  gp=v['group'];k=v['index'];grp=1 if gp=='court' else 3 if gp=='scene' or gp=='city' and k>=47 else 2
  rec(v['raw'],v['name'],grp,('Court officer | personal martial and spell disciplines' if grp==1 else 'Resident | '+', '.join(a[0] if isinstance(a,list) else str(a) for a in v.get('arts',[])[:2]) if gp=='city' else 'Regional occupation | '+v['gear'] if gp=='worker' else 'Season encounter combatant'),k if gp=='city' else 0)
 for raw,row in by.items():
  if any(v['raw']==raw for v in book) or raw.startswith(('LN','tH','Dh')):continue
  name=val(row,'upro',val(row,'unam',''))
  if not name:name={'O000':'Legacy beastmaster','O001':'Legacy far seer','O002':'Legacy war chief','O003':'Legacy storm rider','O004':'Legacy sword master'}.get(raw,'Legacy '+raw)
  rec(raw,name,3,'Original map unit | '+val(row,'unam',name))
 rec('hfoo','Royal Footman',3,'Re-Estize line infantry')
 for j,(name,src,desc,ability) in enumerate(extras):
  raw='sE%02d'%j;baseobj=by.get(src,(src,src,[]));row=(baseobj[0],raw,[]);units[1].append(row);by[raw]=row
  for key,typ in [('umdl',3),('uico',3),('usca',1),('uhpm',0),('ua1b',0),('umpm',0)]:
   v=val(baseobj,key,None)
   if v is not None:patchrow(row,key,typ,v)
  for key,v in [('unam',name),('upro',name),('utip',name),('utub',desc),('uabi',ability),('uhab','')]:patchrow(row,key,3,v)
  rec(raw,name,3 if j>=12 else 2,desc)
 for idx,n in enumerate(shells):
  raw='sH%02d'%idx;row=('hhou',raw,[]);units[1].append(row)
  for key,v in [('unam',names[idx]),('utip',names[idx]),('utub','Select to use the Sovereign Sanctum.'),('umdl','Sanctum\\'+n+'.mdx'),('uico','Sanctum\\'+n+'.blp'),('uabi','Avul'),('upat',''),('utra',''),('ubui','')]:patchrow(row,key,3,v)
  patchrow(row,'ucol',1,48.);patchrow(row,'usca',1,1.10 if idx else .85);patchrow(row,'usma',1,1.4)
 d=('hfoo','sDum',[]);units[1].append(d)
 for k,v in [('unam','Crucible target'),('umdl','Doodads\\LordaeronSummer\\Props\\ArcheryRange\\ArcheryRange.mdl'),('uabi',''),('umvt','foot')]:patchrow(d,k,3,v)
 for k,v in [('uhpm',100000),('umvs',0),('uaen',0)]:patchrow(d,k,0,v)
 (L/'war3map.w3u').write_bytes(pack(units));(L/'catalog.json').write_text(json.dumps(book,ensure_ascii=False),encoding='utf8')
 terrain=bytearray((stage/'war3map.w3e').read_bytes());ar=np.frombuffer(terrain,np.uint8,offset=109).reshape(481,481,7);iy,ix=np.mgrid[:481,:481];x=ix*128-30720-CX;y=iy*128-30720-CY;dist=np.maximum(abs(x)/1840,abs(y)/1370);floor=dist<=1;rim=(dist>1)&(dist<1.15);water=dist<1.24
 for mask,tile,ht in [(water,14,7550),(rim,5,8440),(floor,7,8250)]:
  ar[:,:,0][mask]=ht%256;ar[:,:,1][mask]=ht//256;ar[:,:,2][mask]=0;ar[:,:,3][mask]=32;ar[:,:,4][mask]=tile+(64 if tile==14 else 0);ar[:,:,5][mask]=0;ar[:,:,6][mask]=2
 ar[:,:,4][floor&((abs(x)<150)|(abs(y)<150)|(dist>.86))]=8
 ring=np.hypot(x,y);ar[:,:,4][floor&(ring>550)&(ring<690)]=12
 (L/'war3map.w3e').write_bytes(terrain)
 path=bytearray((stage/'war3map.wpm').read_bytes());p=np.frombuffer(path,np.uint8,offset=16).reshape(1920,1920);yy,xx=np.mgrid[:1920,:1920];d=np.maximum(abs(xx*32-30720-CX)/1840,abs(yy*32-30720-CY)/1370);p[d<1.24]=10;p[d<=1]=64;p[(d>.95)&(d<=1.15)]=14
 (L/'war3map.wpm').write_bytes(path)
 # Render the offshore sanctuary on the actual minimap while preserving every existing district.
 im=Image.open(stage/'war3mapMap.blp').convert('RGB');dr=ImageDraw.Draw(im);ww,hh=im.size;tx=lambda xx:(xx+30720)/61440*(ww-1);ty=lambda yy:(30720-yy)/61440*(hh-1)
 dr.rounded_rectangle((tx(CX-2100),ty(CY+1590),tx(CX+2100),ty(CY-1590)),radius=2,fill='#423e53',outline='#b8a36a');dr.ellipse((tx(CX)-2,ty(CY)-2,tx(CX)+2,ty(CY)+2),fill='#95d6cd');(L/'war3mapMap.blp').write_bytes(blp(im))
 return book
if __name__=='__main__':print(len(produce()),'catalog entries')

