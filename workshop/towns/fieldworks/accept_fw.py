from album_fw import *
from tempfile import TemporaryDirectory
from encounters_fs import register
tag='FieldRegaliaLive'
logs=active.parents[2]/'CustomMapData/NazarickTests'
def val(name):return re.search(r'call Preload\( "(.*?)" \)',(logs/f'{tag}_{name}.txt').read_text(encoding='utf8'))[1]
def verify():
 from time import monotonic,sleep
 expiry=monotonic()+390
 while not (logs/'FieldGong_done.txt').exists():
  assert monotonic()<expiry,'The final gong has not reached the native renderer'
  sleep(2)
 digest=sha(candidate);assert digest==(base/'verified.sha256').read_text()
 spec=json.loads((base/'sites.json').read_text());proof={'sha256':digest,'models':0,'reactions':0,'jobs':0,'physical_selections':0,'tiles':spec['tiles']}
 for k,raw in enumerate(units):
  expected=int.from_bytes(raw.encode(),'big');assert val('actor'+str(k))==f'{expected}|{expected}' and float(val('walk'+str(k)))>40,(raw,val('actor'+str(k)),val('walk'+str(k)))
  for i,activePose in enumerate(('stand','stand','cast')):
   p=root/'characters'/tag/f'{k*3+i}_{activePose}.png';assert p.stat().st_size>50000
  proof['models']+=1
 for k,pos in enumerate(spec['stations']):
  for st in range(4):
   id_,x,y=map(float,val('site'+str(k*4+st)).split('|'))
   # The engine may center a native building on a 128-unit foundation cell. Check
   # the exact nearest cell as well as the requested coordinates and the saved walk map.
   nearest=tuple(round(v/128)*128 for v in pos)
   ground=np.frombuffer((start/'war3map.wpm').read_bytes()[16:],np.uint8).reshape(1920,1920)
   assert int(id_)==int.from_bytes(f'vQ0{k}'.encode(),'big') and (math.dist((x,y),pos)<1 or (x,y)==nearest) and not (ground[int((y+30720)//32),int((x+30720)//32)]&2),(k,st,id_,x,y,pos)
   assert (root/'characters'/tag/f'{36+k*4+st}_stand.png').stat().st_size>50000
  assert val('click'+str(k))==f'{k+1}|{2 if k<3 else 8}|0',(k,val('click'+str(k)))
  proof['physical_selections']+=1
 for n in range(176):
  i=n//2%44+1;offset=3*(n%2);line=val('send'+str(n)).split('|')
  assert line[0]==str(i) and line[-2:]==['0','0']
  for j in range(3):
   st=3 if n>=88 else register[i][j+offset][0]
   assert line[j+1]==f'{st},{i},{st}',(n,j,line[j+1],st)
   proof['reactions']+=1
 assert val('capacity')=='0|0|0|4' and val('wardcap')=='0|4|2300.000'
 assert val('reports')=='1|1' and val('none')=='0' and val('empty')=='0' and val('levy')=='0|4' and val('full')=='0|4' and val('done')=='2|2'
 for k in range(6):
  count,stock,carne,ward,life,mana,sight,alert,repeat=map(float,val('work'+str(k)).split('|'));assert count==1 and stock==3 and repeat==3 and ((k!=0 or carne==6) and (k!=1 or ward==1400) and (k!=3 or abs(life-.75)<.003) and (k!=4 or abs(mana-.4)<.003) and sight==int(k>=2)+int(k==5) and (k!=5 or alert==0)),(k,val('work'+str(k)))
  proof['jobs']+=1
 # Every staged asset must match the native test instance. Only the test entry point and its three observer counters differ.
 with TemporaryDirectory(dir=base) as t:
  h=opened(root/('NewWorldQA-'+tag+'.w3x'));tmp=Path(t)/'entry'
  try:
   for p in stage.rglob('*'):
    if p.is_file():
     pull(h,str(p.relative_to(stage)),tmp);assert sha(tmp)==sha(base/(tag+'.j') if p.name=='war3map.j' else base/'first-gong.mdx' if p.name=='ChallengeGong.mdx' else p),p
  finally:cl(h)
 with TemporaryDirectory(dir=base) as t:
  h=opened(root/'NewWorldQA-FieldGong.w3x');tmp=Path(t)/'entry'
  try:
   for p in stage.rglob('*'):
    if p.is_file():
     pull(h,str(p.relative_to(stage)),tmp);assert sha(tmp)==sha(base/'FieldGong.j' if p.name=='war3map.j' else p),p
  finally:cl(h)
  finalscript=(base/'FieldGong.j').read_text(encoding='utf8');finalscript=finalscript[:finalscript.index('function GongLog takes')]+finalscript[finalscript.index('function main takes'):]
  assert finalscript.replace('\n    call TimerStart(CreateTimer(),5.,false,function GongStart)','')==(stage/'war3map.j').read_text(encoding='utf8')
  assert all((root/'characters/FieldGong'/f'{k}_stand.png').stat().st_size>50000 for k in range(4))
 s=(base/(tag+'.j')).read_text(encoding='utf8')
 s=s[:s.index('function FWLog takes')]+s[s.index('function main takes'):]
 for row in ['    call TimerStart(CreateTimer(),5.,false,function FWStart)','        call SaveInteger(udg_NzLedger,b,96,stance)','    call SaveInteger(udg_NzLedger,-24510,90,LoadInteger(udg_NzLedger,-24510,90)+1)','    call SaveInteger(udg_NzLedger,-24510,91,LoadInteger(udg_NzLedger,-24510,91)+1)','        call SaveInteger(udg_NzLedger,-24510,92,work)']:
  assert s.count(row)==1;s=s.replace('\n'+row,'')
 assert s==(stage/'war3map.j').read_text(encoding='utf8')
 guidewrite(tag);(base/'proof.json').write_text(json.dumps(proof,indent=2));print(proof)
def install():
 expected=json.loads((base/'proof.json').read_text())['sha256'];assert expected==sha(candidate)==(base/'verified.sha256').read_text()
 assert sha(active)==(base/'seed').read_text() and sha(guide)==(base/'guide.seed').read_text()
 atomic(candidate,active);atomic(base/'guide.html',guide);atomic(base/title,guide.parent/title)
 assert sha(active)==expected and sha(base/'guide.html')==sha(guide) and sha(base/title)==sha(guide.parent/title)
 for p in (town,base):(p/'installed.sha256').write_text(expected)
 print('Installed',active,expected)
if __name__=='__main__':install() if 'install' in sys.argv else verify()

