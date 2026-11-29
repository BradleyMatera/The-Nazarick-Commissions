from guide_fs import *
tag=sys.argv[2] if len(sys.argv)>2 else 'ForestScriptureWatch'
logs=active.parents[2]/'CustomMapData/NazarickTests'
def val(k):return re.search(r'call Preload\( "(.*?)" \)',(logs/(tag+'_'+k+'.txt')).read_text(encoding='utf8'))[1]
def check():
 proof=dict(sha256=sha(candidate),tag=tag,dispatches=0,responses=0,recalls=0,walking=0,completed=[])
 assert proof['sha256']==(here/'verified.sha256').read_text()
 for idx in range(176):
  ri=idx%2;i=idx//2%44+1;levy=idx>=88
  assert val('case'+str(idx))==f'{i}|{3 if levy else register[i][ri*3][0]}',(idx,val('case'+str(idx)))
  for g in range(3):
   col=ri*3+g;st,msg=register[i][col]
   if levy:st=3;msg=actions[col]+' '+levies[i][ri]
   msg=msg.replace('’',"'")
   ii,stance,a,b,actual=val(f'group{idx}v{g}').split('|',4)
   dest={1:[0,1],2:[1,2],3:[3,2]}[st]
   assert [int(ii),int(stance)]==[i,st] and a==f'{dest[0]},1' and b==f'{dest[1]},1' and actual==msg,(idx,g,ii,stance,a,b,actual,msg)
   proof['responses']+=1
  proof['dispatches']+=1;assert val('return'+str(idx))=='0';proof['recalls']+=1
 for j in range(10):
  r=(2,8)[j//5];part=[0,1,2,4,5][j%5];_,x,y,_=tours[r][part];px,py,f=map(float,val('view'+str(j)).split('|'))
  assert f==1 and math.dist((px,py),(centers[r][0]+x,centers[r][1]+y))<55,(j,px,py)
  assert (root/'characters'/tag/(str(j)+'_stand.png')).stat().st_size>40000
 assert val('denied')=='1'
 for ri,r in enumerate((2,8)):
  proof['completed'].append(val('earned'+str(r)));assert proof['completed'][-1].startswith('1|1|'),proof
  h,m,d=map(float,val('service'+str(r)).split('|'));assert abs(h-(.62,.52)[ri])<.005 and abs(m-(0.,.20)[ri])<.005 and d==r+1,(r,h,m,d)
  assert val('cameraend'+str(r))=='1' and val('trade'+str(r))=='7|6' and val('closure'+str(r))=='-1|2|1'
 for j,row in enumerate(roles):
  assert [int(v) for v in val('skins'+str(330+j)).strip('|').split('|')]==[int.from_bytes(k.encode(),'big') for k in row[2:]],(j,val('skins'+str(330+j)))
 heroes=json.loads((here/'layout.json').read_text())['heroes'];x,y,a,b=map(float,val('rulers').split('|'))
 assert math.dist((x,y),heroes['Orex'])<320 and math.dist((a,b),heroes['Odrt'])<320,(x,y,a,b,heroes)
 distances=[]
 for mode in range(3):
  for k in range(6):
   i=((32,33),(1,3),(25,33))[mode][k//3]
   stance,*ds=map(int,val(f'station{330+k}v{mode}').split('|'));assert stance==(3 if mode==2 else register[i][k][0]) and max(ds)<=145,(k,mode,stance,ds)
   distances+=ds;proof['walking']+=2
 proof['maximum_distance']=max(distances)
 with TemporaryDirectory(dir=here) as tmp:
  h=opened(root/('NewWorldQA-'+tag+'.w3x'));dest=Path(tmp)/'entry'
  try:
   for p in out.rglob('*'):
    if p.is_file():assert extract(h,str(p.relative_to(out)).encode(),str(dest),0) and sha(dest)==sha(here/(tag+'.j') if p.name=='war3map.j' else inp/'war3map.wtg' if p.name=='war3map.wtg' else p)
  finally:cl(h)
 test=(here/(tag+'.j')).read_text(encoding='utf8');test=test[:test.index('function FSLog takes')]+test[test.index('function main takes'):];test=test.replace('\n    call TimerStart(CreateTimer(),5.,false,function FSStart)','')
 assert test==(out/'war3map.j').read_text(encoding='utf8')
 write(tag);(here/'proof.json').write_text(json.dumps(proof,indent=2));print(proof)
def install():
 expected=(here/'verified.sha256').read_text();assert sha(candidate)==expected==json.loads((here/'proof.json').read_text())['sha256']
 assert sha(active)==(here/'seed').read_text() and sha(guide)==(here/'guide.seed').read_text()
 assert (here/'guide.html').read_text(encoding='utf8').count('id="forest-scripture"')==1
 atomic(candidate,active);atomic(here/'guide.html',guide);atomic(here/atlasname,guide.parent/atlasname)
 assert sha(active)==expected and sha(here/'guide.html')==sha(guide) and sha(here/atlasname)==sha(guide.parent/atlasname)
 for p in (town,here):(p/'installed.sha256').write_text(expected)
 print('Installed',active,expected)
if __name__=='__main__':install() if 'install' in sys.argv else check()

