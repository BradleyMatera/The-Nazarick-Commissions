from province_album import *
from html.parser import HTMLParser
from release import atomic
from tempfile import TemporaryDirectory
def verify():
 changed=json.loads((P/'changed.json').read_text());before=opened(seed);after=opened(candidate)
 try:
  with TemporaryDirectory(dir=P) as t:
   def read(h,key):
    dest=Path(t)/'entry';assert extract(h,key.encode(),str(dest),0),key;return dest.read_bytes()
   old=set(read(before,'(listfile)').decode().splitlines());now=set(read(after,'(listfile)').decode().splitlines());assert old<=now and now-old==set(changed)-old
   for key in old-set(changed)-{'(listfile)','(attributes)'}:assert read(before,key)==read(after,key),key
   for key,f in changed.items():assert read(after,key)==Path(f).read_bytes(),key
   units=parse(read(after,'war3map.w3u'));ud={r[1]:r for r in units[1]};oldud={r[1]:r for r in parse(read(before,'war3map.w3u'))[1]};assert len(ud)==len(units[1])==len(oldud)+len(profiles)
   abl=parse(read(after,'war3map.w3a'),True);skills={r[1]:r for r in abl[1]};a0=parse(read(before,'war3map.w3a'),True);assert abl[0]==a0[0] and all(r==prior or (r[:2]==prior[:2] and r[1][:2] in ('tA','tD') and r[1][2:].isdigit() and r[2]==[(f,t,l,6 if f=='Ncl6' else ptr,val,base) for f,t,l,ptr,val,base in prior[2]]) for r,prior in zip(abl[1],a0[1])) and len(abl[1])==len(a0[1])+2*len(arts.arts)
   script=read(after,'war3map.j').decode('utf8');custom=enc(script[script.index('function NzSay '):script.index('function InitCustomTriggers ')].strip())+bytes(1);assert read(after,'war3map.wct').endswith(custom)
   assert 'NazarickTests' not in script and 'function PVTrial' not in script
   imp=read(after,'war3map.imp');imps=[n[1:].decode() for n in imp[8:].split(bytes(1)) if n];assert len(imps)==u32(imp,4) and (now-old)<=set(imps)
   records=json.loads(manifest.read_text());donors={}
   def nodes(buf):
    out=[];p=0
    while p<len(buf):out.append(buf[p+4:p+96]);p+=u32(buf,p)+8
    assert p==len(buf);return out
   for raw,pr in profiles.items():
    row=ud[raw];path=getval(row,'umdl');assert path=='House\\'+raw+'.mdx';oldrow=oldud[raw];earlier=records[raw]['old'];assert ud[earlier][0]==oldrow[0] and getval(ud[earlier],'umdl')==getval(oldrow,'umdl')
    if raw in arts.arts:
     for k,sk in enumerate(arts.spells(raw)):
      assert sk in getval(row,'uabi').split(',') and getval(skills[sk],'anam')==arts.arts[raw][k][0]
      mode=arts.arts[raw][k][1];m=arts.modes.index(mode) if mode in arts.modes else 10;assert ('Cast\\'+arts.fx[m]+'.mdx') in now
    src=dict(chunks(read(after,path)));rig=pr[0]
    if rig not in donors:donors[rig]=dict(chunks((C/'studio/references'/(rig+'.mdx')).read_bytes()))
    base=donors[rig];assert src[b'PIVT']==base[b'PIVT'] and src[b'BPOS']==base[b'BPOS'] and nodes(src[b'BONE'])==nodes(base[b'BONE']) and src[b'BONE']!=base[b'BONE'],raw
    seq=src[b'SEQS'];assert seq[17*132:17*132+17].startswith(b'Spell Special One') and seq[17*132+80:17*132+88]!=seq[18*132+80:18*132+88]
    geo=list(entries(src[b'GEOS']));d=db[rig];extra=geo[len(d['geo']):];assert len(extra)==4,raw
    joints={b['id'] for b in d['bones']}
    for rec in extra:
     pos=part(rec,b'VRTX','<f4',3);faces=part(rec,b'PVTX','<u2',1);skin=part(rec,b'SKIN','<u2',1).reshape(-1,8);assert np.isfinite(pos).all() and len(pos)==len(skin) and faces.max()<len(pos) and (skin[:,4:].sum(1)==255).all() and set(skin[:,:4][skin[:,4:]>0])<=joints,raw
    for j in range(0,len(src[b'TEXS']),268):
     tex=src[b'TEXS'][j+4:j+264].split(bytes(1))[0].decode()
     if tex.startswith(('House\\','Forge\\')):assert tex in now,tex
   changed_existing=sorted(old&set(changed));assert set(changed_existing)=={'war3map.w3a','war3map.w3u','war3map.j','war3map.wct','war3map.imp'},changed_existing
   (P/'verified.sha256').write_text(digest(candidate));print(len(old),'prior paths;',len(now-old),'new imports;',len(donors),'donor skeletons; all existing content outside the five tables and scripts byte-identical.')
 finally:cl(before);cl(after)
def evidence():
 ev=evidence_rows();assert set(ev)==set(profiles),list(set(profiles)-set(ev));covered=defaultdict(int);proof={}
 assert payload('ProvincialFinalWorld','placed')=='60 / 60'
 worker,still,greeted=map(int,payload('ProvincialFinalWorld','workers').split('/'));assert worker==56 and still>0 and still==greeted,(worker,still,greeted)
 assert payload('ProvincialFinalWorld','initiative')=='1 / 1'
 pair=payload('ProvincialFinalWorld','fit').split(' / ');assert pair[0]==pair[1]
 for frame in list(range(800,804))+list(range(810,818)):assert (C/'ProvincialFinalWorld'/(str(frame)+'_stand.png')).is_file(),frame
 for raw,(tag,n,shots) in ev.items():
  assert (active.parents[2]/'CustomMapData/NazarickTests'/(tag+'_done.txt')).exists(),tag
  rc=int.from_bytes(raw.encode(),'big');f=[int(x.strip()) for x in payload(tag,'actor'+str(n)).split('/')];assert f[:3]==[rc,rc,2],(raw,tag,f)
  assert float(payload(tag,'walk'+str(n)))>5,(raw,tag)
  assert tag.startswith('ProvincialFinal'),(raw,tag)
  if raw in reserve or raw in ('sE29','sE30'):assert tag not in ('ProvincialFinalCast','ProvincialFinalProbe'),(raw,tag)
  if raw in arts.arts:
   for k,sk in enumerate(arts.spells(raw)):
    a=payload(tag,'order'+str(n)+'_'+str(k)).split(' / ');assert list(map(int,a[:3]))==[int.from_bytes(sk.encode(),'big'),1,1],(raw,a)
    effect=payload(tag,'effect'+str(n)+'_'+str(k)).split(' / ');assert int(effect[0])>=1
  if group(raw)=='city':
   for k in range(2):assert payload(tag,'cityorder'+str(n)+'_'+str(k))=='1'
  proof[raw]={'trial':tag,'actor':n,'walk':float(payload(tag,'walk'+str(n))),'actions':f[2]}
  for fn in shots:
   with Image.open(fn) as im:assert im.width>=800 and im.height>=450
  covered[tag]+=1
 with TemporaryDirectory(dir=P) as f:
  tmp=Path(f)/'model'
  for tag in covered:
   h=opened(root/('NewWorldQA-'+tag+'.w3x'));others=0
   try:
    for raw,record in proof.items():
     if record['trial']!=tag:continue
     file=assets/(raw+'.mdx');assert extract(h,('House'+chr(92)+raw+'.mdx').encode(),str(tmp),0) and digest(tmp)==digest(file),(tag,raw)
     record['modelSha256']=digest(file);others+=1
   finally:cl(h)
   assert others==covered[tag]
 (P/'playtest.json').write_text(json.dumps(proof,indent=2))
 print(dict(covered),'passed in Warcraft III')
def install():
 evidence();proof=(P/'verified.sha256').read_text();assert proof==digest(candidate)
 assert digest(active) in (digest(seed),proof);assert digest(guide) in ((P/'guide.seed').read_text(),digest(P/'guide.html'))
 txt=(P/'guide.html').read_text(encoding='utf8');HTMLParser().feed(txt);assert all('<summary>'+escape(name(raw))+'</summary>' in txt for raw in profiles) and all(x in txt for x in ('province-gallery','model-gallery','Command directory',str(26+len(profiles))+' gallery entries','Sixfold Slash of Light','Twin stilettos'))
 if digest(active)!=proof:atomic(candidate,active)
 assert digest(active)==proof
 atomic(P/'guide.html',guide);atomic(P/'New World cast.jpg',guide.parent/'New World cast.jpg');(P/'installed.sha256').write_text(proof);(D/'installed.sha256').write_text(proof);print(active,active.stat().st_size,proof)
if __name__=='__main__':install() if 'install' in sys.argv else evidence() if 'evidence' in sys.argv else verify()

