from base_fw import *
p=base/'accept_fw.py';s=p.read_text(encoding='utf8')
s=s.replace(' digest=sha(candidate);', ''' from time import monotonic,sleep
 expiry=monotonic()+390
 while not (logs/'FieldGong_done.txt').exists():
  assert monotonic()<expiry,'The final gong has not reached the native renderer'
  sleep(2)
 digest=sha(candidate);''').replace("if p.name=='war3map.j' else p),p","if p.name=='war3map.j' else base/'first-gong.mdx' if p.name=='ChallengeGong.mdx' else p),p")
needle=" s=(base/(tag+'.j')).read_text(encoding='utf8')"
block=""" with TemporaryDirectory(dir=base) as t:
  h=opened(root/'NewWorldQA-FieldGong.w3x');tmp=Path(t)/'entry'
  try:
   for p in stage.rglob('*'):
    if p.is_file():
     pull(h,str(p.relative_to(stage)),tmp);assert sha(tmp)==sha(base/'FieldGong.j' if p.name=='war3map.j' else p),p
  finally:cl(h)
  finalscript=(base/'FieldGong.j').read_text(encoding='utf8');finalscript=finalscript[:finalscript.index('function GongLog takes')]+finalscript[finalscript.index('function main takes'):]
  assert finalscript.replace('\\\\n    call TimerStart(CreateTimer(),5.,false,function GongStart)','')==(stage/'war3map.j').read_text(encoding='utf8')
  assert all((root/'characters/FieldGong'/f'{k}_stand.png').stat().st_size>50000 for k in range(4))
"""
assert s.count(needle)==1;s=s.replace(needle,block+needle);p.write_text(s,encoding='utf8')
p=base/'album_fw.py';s=p.read_text(encoding='utf8');s=s.replace("try:im=frame(tag,k*3 if k<12 else 36+4*(k-12)+1,'stand')","try:im=frame('FieldGong',1,'stand') if k==13 and not partial else frame(tag,k*3 if k<12 else 36+4*(k-12)+1,'stand')");s=s.replace("if n<36 else","if n<36 and tag!='FieldGong' else").replace('frame(tag,40+j,"stand")','frame("FieldGong",j,"stand")');p.write_text(s,encoding='utf8')
p=base/'cleanup.ps1';s=p.read_text().replace("'FieldRegaliaA','FieldRegaliaLive'","'FieldRegaliaA','FieldRegaliaLive','FieldGong'");p.write_text(s)

