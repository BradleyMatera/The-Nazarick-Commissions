from pathlib import Path
from build import C,D,root,out,rows,parse,pack,patchrow,q,enc,compilej,i,z,basefile,target,shutil,opened,add,cl
import json,re,struct
from courtlib import blp,Image
jobs=['Field hand','Guild runner','Trail scout','Camp quartermaster','Reed fisher','Academy courier','Market porter','Burial gardener','Chapel scribe','Salt porter','Pack handler','Council courier','Cattle keeper','Granary porter','Herb gatherer']
ward=[3,24,28,32,11,46,37,21,22,27,26,25,24,27,28]
gear=['grain','seal','bow','book','spear','seal','grain','herbs','book','grain','spear','book','spear','grain','herbs']
hair=['braid','crop','hood','beard','lizard','bob','bun','hood','crop','beard','loose','braid','crop','goblin','elf']
def init():
 citizens=[]
 for r in range(15):
  key='wC%02d'%r;src='tU%02d'%ward[r];v=dict(raw=key,name=jobs[r],index=65+r,group='worker',gear=gear[r],cut=hair[r],face=None,arts=[],accent='daa455')
  citizens.append(v)
  for suff in ('','Cloth'):
   srcpath=out/'Cast'/(src+suff+'.blp')
   if srcpath.exists():shutil.copyfile(srcpath,out/'Cast'/(key+suff+'.blp'))
 (C/'workers.json').write_text(json.dumps(citizens))
def extend():
 file=out/'war3map.w3u';units=parse(file.read_bytes())
 for r in range(15):
  k='wC%02d'%r;row=('nvil',k,[]);units[1].append(row);patchrow(row,'unam',3,jobs[r]);patchrow(row,'umdl',3,'Cast\\'+k+'.mdx')
 file.write_bytes(pack(units));zns=json.loads((D/'zones.json').read_text());s=(out/'war3map.j').read_text(encoding='utf8')
 for n,(r,*_) in enumerate(zns):
  a='    call SaveUnitHandle(udg_NzLedger,'+str(-12200-n)+',60,u)'
  assert s.count(a)==1;s=s.replace(a,"    call BlzSetUnitSkin(u,'wC%02d')\n"%r+a)
 # Let a worker finish their work motion upon reaching their actual route endpoint.
 a='            set alarm=EnvTerms(r)=="export restrictions"'
 assert s.count(a)==1
 s=s.replace(a,a+'''
            if not alarm and ((LoadBoolean(udg_NzLedger,b,61) and IsUnitInRangeXY(u,LoadReal(udg_NzLedger,b,3),LoadReal(udg_NzLedger,b,4),160.)) or (not LoadBoolean(udg_NzLedger,b,61) and IsUnitInRangeXY(u,LoadReal(udg_NzLedger,b,0),LoadReal(udg_NzLedger,b,1),160.))) and not LoadBoolean(udg_NzLedger,b,63) then
                call SaveBoolean(udg_NzLedger,b,63,true)
                call SetUnitAnimationByIndex(u,16)
                call QueueUnitAnimation(u,"stand")
            else
                call SaveBoolean(udg_NzLedger,b,63,false)''')
 a='            call SaveBoolean(udg_NzLedger,b,61,not LoadBoolean(udg_NzLedger,b,61))';assert s.count(a)==1;s=s.replace(a,a+'\n            endif')
 (out/'war3map.j').write_bytes(enc(s));compilej(out/'war3map.j');w=(stage_wct:=D/'staging'/'war3map.wct').read_bytes();p=w.index(b'function NzSay ');c=enc(s[s.index('function NzSay '):s.index('function InitCustomTriggers ')].strip())+b'\0';(out/'war3map.wct').write_bytes(w[:p-4]+i(len(c))+c)
 h=opened(target,False)
 try:
  for name in ('war3map.w3u','war3map.j','war3map.wct'):
   assert add(h,str(out/name),name.encode(),0x80000200,2,2)
 finally:cl(h)
if __name__=='__main__':
 import sys
 (init if 'init' in sys.argv else extend)()

