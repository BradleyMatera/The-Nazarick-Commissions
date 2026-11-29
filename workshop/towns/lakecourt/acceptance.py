from guidebook import *
from tempfile import TemporaryDirectory
logs=active.parents[2]/'CustomMapData/NazarickTests'
def val(k):
 p=logs/f'{tag}_{k}.txt'
 return re.search(r'call Preload\( "(.*?)" \)',p.read_text(encoding='utf8'))[1]
def check():
 hd=sha(candidate);assert hd==(work/'verified.sha256').read_text()
 proof={'sha256':hd,'tag':tag,'arrivals':0,'receptions':0,'recalls':0}
 for idx in range(176):
  r=4+idx%2;officer=(idx//2)%44+1;levy=idx>=88
  regionId,i,stance,defects,msg=val('case'+str(idx)).split('|',4)
  baseline,dialogue=register[officer][1 if r==4 else 0]
  expected=writs[officer][1 if r==4 else 0] if levy else dialogue
  assert [int(regionId),int(i),int(stance),int(defects)]==[r,officer,3 if levy else baseline,0] and expected in msg,(idx,'district',msg)
  proof['receptions']+=1;proof['arrivals']+=1
  if r==4:
   for k in range(4):
    i,stance,defects,msg=val(f'clan{idx}v{k}').split('|',3)
    baseline,dialogue=register[officer][2+k]
    expected=writs[officer][1] if levy else dialogue
    assert [int(i),int(stance),int(defects)]==[officer,3 if levy else baseline,0] and expected in msg,(idx,k,msg);proof['receptions']+=1
  assert val('return'+str(idx))=='0';proof['recalls']+=1
 for j in range(10):
  r=4+j//5;part=[0,1,2,4,5][j%5];_,x,y,_=tours[r][part];px,py,fog=map(float,val('view'+str(j)).split('|'))
  assert fog==1 and math.dist((px,py),(centers[r][0]+x,centers[r][1]+y))<50,(j,px,py)
  assert (root/'characters'/tag/(str(j)+'_stand.png')).stat().st_size>35000
 for r in (4,5):
  assert val('earned'+str(r)).startswith('1|1|') and val('board'+str(r))==str(r+1) and val('cameraend'+str(r))=='1'
  proof['chapter'+str(r)]=val('earned'+str(r))
 assert val('denied')=='1' and val('fishtrade')=='10|8' and val('warrant')=='10|6|1' and val('embargo')=='2|2|-1'
 h,m,ward,cd=map(float,val('service4').split('|'));assert abs(h-.58)<.003 and abs(m-.12)<.003 and cd==1
 h,m,ward,cd=map(float,val('service5').split('|'));assert ward==1800 and cd==1
 walks=[[list(map(int,val(f'walking{k}v{m}').strip('|').split('|'))) for k in range(6)] for m in range(3)]
 assert all(sum(map(len,mode))==14 and all(d<=180 for line in mode for d in line) for mode in walks),walks
 proof.update(walkDistances=walks,fishTrade=val('fishtrade'),warrant=val('warrant'),embargo=val('embargo'))
 with TemporaryDirectory(dir=work) as temp:
  dest=Path(temp)/'entry';h=opened(root/('NewWorldQA-'+tag+'.w3x'))
  try:
   for p in out.rglob('*'):
    if not p.is_file():continue
    assert extract(h,str(p.relative_to(out)).encode(),str(dest),0)
    assert sha(dest)==sha(work/(tag+'.j') if p.name=='war3map.j' else p)
  finally:cl(h)
 delta=(work/(tag+'.j')).read_text(encoding='utf8');delta=delta[:delta.index('function LCLog takes')]+delta[delta.index('function main takes'):]
 delta=delta.replace('\n    call TimerStart(CreateTimer(),5.,false,function LCStart)','');assert delta==(out/'war3map.j').read_text(encoding='utf8')
 write(tag);(work/'proof.json').write_text(json.dumps(proof,indent=2));print(proof)
def install():
 expected=(work/'verified.sha256').read_text()
 assert sha(candidate)==expected==json.loads((work/'proof.json').read_text())['sha256']
 assert sha(active)==(work/'seed').read_text() and sha(guide)==(work/'guide.seed').read_text()
 assert (work/'guide.html').read_text(encoding='utf8').count('id="lake-and-empire"')==1
 atomic(candidate,active);assert sha(active)==expected
 atomic(work/'guide.html',guide);atomic(work/(tag+' atlas.jpg'),guide.parent/'Lake and Empire atlas.jpg')
 for p in (D,work):(p/'installed.sha256').write_text(expected)
 print('Installed',active,expected)
if __name__=='__main__':install() if 'install' in sys.argv else check()
