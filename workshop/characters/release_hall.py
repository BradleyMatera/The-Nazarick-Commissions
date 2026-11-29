from vault_compile import *
from tempfile import TemporaryDirectory
from html.parser import HTMLParser
from nativeforge import chunks,entries,db
import hashlib
from workshop_guide import gallery
from orders import chapters
def verify():
 candidate=L/'workspace.tmp';h=opened(candidate);existing=opened(active)
 with TemporaryDirectory(dir=L) as d:
  p=Path(d)/'read'
  def pull(a,k):assert extract(a,k.encode(),str(p),0),k;return p.read_bytes()
  try:
   names=set(pull(h,'(listfile)').decode().splitlines());before=set(pull(existing,'(listfile)').decode().splitlines());assert not(before-names),before-names
   changed=[]
   for k in before:
    if k in ('(listfile)','(attributes)'):continue
    if pull(h,k)!=pull(existing,k):changed.append(k)
   allowed={'war3map.j','war3map.wct','war3map.w3u','war3map.w3e','war3map.wpm','war3mapMap.blp','war3map.imp'}
   assert set(changed)<=allowed,changed
   imp=pull(h,'war3map.imp');assert len(imp[8:].split(b'\0'))-1==u32local(imp,4)
   for raw,rig in [('N000','sorceress'),('N001','cryptlord')]:
    base=dict(chunks(pull(h,'Forge\\'+raw+'Base.mdx')));model=dict(chunks(pull(h,'Forge\\'+raw+'.mdx')))
    for k in ['BONE','PIVT','GEOA','BPOS','CAMS','ATCH','EVTS','FAFX']:assert base[k.encode()]==model[k.encode()],(raw,k)
    assert model[b'SEQS'][19*132:]==base[b'SEQS'];assert len(list(entries(model[b'GEOS'])))==4+len(list(entries(base[b'GEOS'])))
    for geo,original in zip(entries(model[b'GEOS']),entries(base[b'GEOS'])):
     assert geo[geo.index(b'SKIN'):geo.index(b'UVAS')]==original[original.index(b'SKIN'):original.index(b'UVAS')],raw
    for b in [base,model]:
     for j in range(0,len(b[b'TEXS']),268):
      tex=b[b'TEXS'][j+4:j+264].split(b'\0',1)[0].decode()
      if tex.startswith('Forge\\'):assert tex in names,tex
   s=pull(h,'war3map.j').decode();w=pull(h,'war3map.wct');assert 'NazarickTests' not in s and 'SalAudit' not in s and 'TrialRun' not in s
   a=w.index(b'function NzSay ');assert w[a:-1]==enc(s[s.index('function NzSay '):s.index('function InitCustomTriggers ')].strip());assert b'VaultSearchBox' in pull(h,'Sanctum\\Register.fdf')
   reg=json.loads((L/'catalog.json').read_text());assert len(set(v['raw'] for v in reg))==len(reg) and len(reg)==199;assert all(k in names for k in ['Forge\\N000.mdx','Forge\\N001.mdx','Sanctum\\Register.toc']);assert all('Sanctum\\'+k+'.mdx' in names for k in shells)
   ext=sorted(names-before);print('All',len(before),'preexisting archive names retained;',len(names),'total entries;',len(changed),'updated preexisting components;',len(reg),'distinct register types;',sum(len(a) for _,a in chapters),'field-order actions.')
  finally:cl(h);cl(existing)
def docs():
 gallery('SovereignHall');t=(L/'guide.html').read_text(encoding='utf8');t=t.replace('The same desk also opens the season guide, command directory and independent guardian dispatch board.','The same desk opens the season guide, command directory and independent guardian dispatch board. The Field orders button offers seven sections of executable commands. Choosing a field order returns Ainz to the entry beacon, so local actions take effect at that location.');t=t.replace('The in-game register filtered to Albedo.','The in-game register filtered to Albedo.');(L/'guide.html').write_text(t,encoding='utf8');HTMLParser().feed(t)
 proof=L/'Model comparison.jpg';im=Image.new('RGB',(1160,660),'#171c24');draw=ImageDraw.Draw(im);f=ImageFont.truetype('C:/Windows/Fonts/segoeui.ttf',20);bold=ImageFont.truetype('C:/Windows/Fonts/segoeuib.ttf',25)
 for n,(page,unit,base) in enumerate([(2,'Albedo','Sorceress'),(3,'Cocytus','Crypt Lord')]):
  x=n*580;draw.text((x+23,16),base+'  /  '+unit,font=bold,fill='#ead8ac')
  for row,pose in enumerate(['stand','cast']):
   p=C/'SovereignHall'/f'{page}_{pose}.png';crop=Image.open(p).convert('RGB').crop((144,75,730,354));crop.thumbnail((565,264));im.paste(crop,(x+8,62+row*295));draw.text((x+18,327+row*295),'At rest' if not row else 'Attack',font=f,fill='#c7cbd2')
 im.save(proof,quality=95)
def install():
 assert digest(active)==(D/'installed.sha256').read_text().strip(),'The installed map changed'
 logs=maps.parents[1]/'CustomMapData'/'NazarickTests'
 def check(tag,expect):assert expect in (logs/(tag+'.txt')).read_text(),(tag,expect)
 checks={'SovereignHall_catalog':'199/199','SovereignHall_gate':'"1"','SovereignHall_fit':'"1"','SovereignHall_restore':'"1"','SovereignHall_done':'Returned 1','OrdersBench_input':'Albedo | 2 | 2','OrdersBench_orders':'9420','OrdersBench_clone':'original unchanged 1','OrdersBench_depart':'"1"','OrdersBench_regions':'15/15','OrdersBench_limit':'96 then 0','OrdersBench_reset':'"1"','OrdersBench_done':'completed'}
 for k,v in checks.items():check(k,v)
 atomic(L/'workspace.tmp',active);atomic(L/'guide.html',guide);atomic(L/'Model comparison.jpg',guide.parent/'Model comparison.jpg');(D/'installed.sha256').write_text(digest(active));print('Installed and rehashed',active,digest(active))
if __name__=='__main__':
 from PIL import ImageFont
 if 'install' in sys.argv:install()
 else:verify();docs()

