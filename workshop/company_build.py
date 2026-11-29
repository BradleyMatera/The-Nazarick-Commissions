from company_design import *
from depthdata import previous,depth,work as dw,opened,cl,extract,add,s,fn,c_void_p,c_uint,get_last_error,shutil,hashlib,read,enc,jf,patchrow,pack,parse,i,z,deepcopy
from depthbuild import compilej
from courtlib import q
from pathlib import Path
import re,struct
outdir=folder/'work'
title='Overlord - Court of Nazarick'
base=previous.with_name('Overlord - Depths of Nazarick.w3x')
assert hashlib.sha256(base.read_bytes()).hexdigest()=='47fde759fc22503fdbb264265e10dc7e3c3ebf683f4e78fdba744ea7aa85d2c5'
def readbase(n):return (dw/n).read_bytes() if (dw/n).exists() else read(n)
def save(n,b):(outdir/n).write_bytes(b)
orderlist={'p':['flamestrike','blizzard','shockwave','rainoffire'],'s':['thunderclap','roar','howlofterror','fanofknives'],'t':['acidbomb','thunderbolt','doom','chainlightning'],'a':['acidbomb','thunderbolt','doom','chainlightning']}
def desc(ops):return ' '.join(op(tok)[1] for tok in ops.split())
renames={'Wing Buffet':'Tail Feint','Azure Breath':'Static Discharge','Aerial Sweep':'Canopy Sweep','Scale Ward':'Camouflage Guard','Guardian Dragon':'Itzamna Scout'}
def correct(t):
 for a,b in renames.items():t=t.replace(a,b)
 return t
def objects():
 units=parse(readbase('war3map.w3u'));sp=parse(readbase('war3map.w3a'),True);um={r[1]:r for r in units[1]};am={r[1]:r for r in sp[1]}
 patchrow(am['CFlb'],'aub1',3,'Open this companion\'s twelve pages. Their signature school starts equipped. Select Personal arts for the previous four personal techniques. Related preparations share recovery.',1)
 for j,(m,kit) in enumerate(zip(members,kits)):
  row=um[m['raw']];old=dict((v[0],v[4]) for v in row[2])
  before=','.join(m['pages'][0][1]);assert before in old['uabi']
  patchrow(row,'uabi',3,old['uabi'].replace(before,','.join(spellid(j,k) for k in range(4))))
  patchrow(row,'utub',3,correct(m['role'])+'. '+kit['school']+' is equipped. Open the character folio with B.')
  # Normal attack orders match the character as well as the signature page.
  ranged={1:(720,1.38,'pierce','Abilities\\Weapons\\Arrow\\ArrowMissile.mdl'),2:(520,1.85,'magic','Abilities\\Weapons\\KeeperGroveMissile\\KeeperGroveMissile.mdl'),10:(720,1.45,'magic','Abilities\\Weapons\\FarseerMissile\\FarseerMissile.mdl'),11:(1150,2.20,'pierce',''),13:(560,1.28,'pierce','Abilities\\Weapons\\CryptFiendMissile\\CryptFiendMissile.mdl'),35:(620,1.80,'magic','Abilities\\Weapons\\FireBallMissile\\FireBallMissile.mdl')}
  melee={0:(175,1.82),3:(220,1.36),4:(170,1.56),5:(220,1.36),6:(115,.98),8:(120,1.1),9:(150,1.56),12:(110,1.39),15:(245,2.70),24:(200,1.54),25:(140,1.2),26:(145,1.45),27:(160,1.66),28:(150,1.25),30:(160,1.57),36:(170,1.20),41:(165,1.4)}
  if j in melee or j in ranged:
   rr,speed=(melee.get(j) or ranged[j])[:2]
   for field,ty,val in [('ua1r',0,rr),('ua1c',2,speed),('ua1w',3,('missile' if ranged[j][3] else 'instant') if j in ranged else 'normal'),('ua1m',3,ranged[j][3] if j in ranged else ''),('uacq',2,float(max(470,rr+55)))]:patchrow(row,field,ty,val)
   if j in ranged:
    patchrow(row,'ua1t',3,ranged[j][2]);patchrow(row,'ua1z',0,1450)
  if j in [19,33,34,39,40,43]:patchrow(row,'uaen',0,0)
  if j==26:
   patchrow(row,'umvt',3,'foot');patchrow(row,'ua1r',0,160);patchrow(row,'ua1w',3,'normal');patchrow(row,'umvh',2,0.0)
   for _,skills in m['pages']:
    for raw in skills:
     for key,ty,lev,ptr,v,_ in list(am[raw][2]):
      if isinstance(v,str) and correct(v)!=v:patchrow(am[raw],key,ty,correct(v),lev,ptr)
  for k,(name,shape,ops) in enumerate(kit['moves']):
   raw=spellid(j,k);assert raw not in am;parent,_,mods=am[{'t':'Az00','a':'Az70','s':'Az01','p':'Az13'}[shape]]
   row2=parent,raw,deepcopy(mods);sp[1].append(row2);cd=timing(j,k);rng=reach(j,k,shape)
   for key,t,val,lv,pt in [('anam',3,name,0,0),('atp1',3,name+' ['+'QWER'[k%4]+']',1,0),('aub1',3,desc(ops)+f'|n|cffffda90{cd}s recovery | '+(kit['school'] if k<4 else kit['discipline'])+'|r',1,0),('Ncl6',3,orderlist[shape][k%4],1,6),('ahky',3,'QWER'[k%4],0,0),('abpx',0,k%4,0,0),('acdn',2,float(cd),1,0),('aran',2,float(rng),1,0),('aart',3,icon(j,k),0,0),('acat',3,'',0,0),('atat',3,'',0,0)]:patchrow(row2,key,t,val,lv,pt)
   if shape=='a':patchrow(row2,'atar',3,'air,ground,friend,self,organic,mechanical,hero,nonhero,vulnerable,invulnerable',1)
 for par,raw,name,model in [('uaco','rvOF','Blood Offering','units\\critters\\BlackStagMale\\BlackStagMale.mdl'),('hkni','rvEC','Einherjar','Court\\E003.mdx')]:
  row=par,raw,[];units[1].append(row)
  for key,t,val in [('unam',3,name),('utip',3,name),('uabi',3,''),('umdl',3,model),('uhpm',0,1800),('ufoo',0,0),('ubba',0,0),('ubdi',0,0)]:patchrow(row,key,t,val)
 save('war3map.w3u',pack(units));save('war3map.w3a',pack(sp,True))
def script():
 s=readbase('war3map.j').decode().replace('\r','')
 helper=jf('CompanyMove','unit u, real x, real y','if not IsTerrainPathable(x,y,PATHING_TYPE_WALKABILITY) then\ncall SetUnitPosition(u,x,y)\nendif')+jf('CompanyWard','unit u, real amount','call SaveReal(udg_NzLedger,GetHandleId(u),8,NzClock()+8.)\ncall SaveReal(udg_NzLedger,GetHandleId(u),9,amount)')
 helper+=jf('CompanyField','unit c, real x, real y, real radius, real amount, integer mode','''local group g=CreateGroup()
local unit v
call GroupEnumUnitsInRange(g,x,y,radius,null)
loop
set v=FirstOfGroup(g)
exitwhen v==null
call GroupRemoveUnit(g,v)
if NzEnemy(c,v) then
 if mode==0 then
 call SaveReal(udg_NzLedger,GetHandleId(c),GetHandleId(v),NzClock()+amount)
 elseif mode==1 and not IsUnitType(v,UNIT_TYPE_STRUCTURE) then
 call IssueTargetOrder(v,"attack",c)
 elseif mode==2 and not IsUnitType(v,UNIT_TYPE_HERO) and not IsUnitType(v,UNIT_TYPE_STRUCTURE) and GetUnitLevel(v)<8 then
 call NzFreeze(v,amount)
 endif
elseif mode==3 and IsUnitAlly(v,GetOwningPlayer(c)) and GetWidgetLife(v)>.405 then
 call SetUnitState(v,UNIT_STATE_MANA,GetUnitState(v,UNIT_STATE_MANA)+amount)
endif
endloop
call DestroyGroup(g)
set g=null''')
 helper+=jf('CompanyOffer','unit c','''local group g=CreateGroup()
local unit v
local boolean found=false
call GroupEnumUnitsInRange(g,GetUnitX(c),GetUnitY(c),700.,null)
loop
set v=FirstOfGroup(g)
exitwhen v==null or found
call GroupRemoveUnit(g,v)
if GetUnitTypeId(v)=='rvOF' and GetOwningPlayer(v)==GetOwningPlayer(c) and GetWidgetLife(v)>.405 then
call KillUnit(v)
set found=true
endif
endloop
call DestroyGroup(g)
set g=null
set v=null
return found''','boolean')
 for j,kit in enumerate(kits):
  raw=kit['raw'];page=members[j]['pages'][0];oldids=page[1]
  section=re.search('(?ms)^function CourtLoad'+str(j+1)+' takes .*?^endfunction',s)[0];mod=section.replace('"Personal arts"',q(kit['school']))
  for k,old in enumerate(oldids):
   lookup=f"'{raw}',{k},'{old}'";assert lookup in mod;mod=mod.replace(lookup,f"'{raw}',{k},'{spellid(j,k)}'")
  mod=mod.replace('endfunction',f"    call SaveStr(udg_NzLedger,'{raw}',110,\"Personal arts\")\n"+''.join(f"    call SaveInteger(udg_NzLedger,'{raw}',{40+k},'{old}')\n" for k,old in enumerate(oldids))+'endfunction');mod=mod.replace('endfunction',f"    call SaveStr(udg_NzLedger,'{raw}',111,{q(kit['discipline'])})"+chr(10)+''.join(f"    call SaveInteger(udg_NzLedger,'{raw}',{44+k},'{spellid(j,k+4)}')"+chr(10) for k in range(4))+'endfunction');s=s.replace(section,mod)
  body=f'''local integer ck=GetHandleId(c)
local integer districtId
local real ox=GetUnitX(c)
local real oy=GetUnitY(c)
local real angle
local real val
local real dist
local unit v
local string fx={q('Retinue'+chr(92)+raw+'.mdx')}
if u!=null then
set x=GetUnitX(u)
set y=GetUnitY(u)
elseif x==0 and y==0 then
set x=ox
set y=oy
endif
set angle=Atan2(y-oy,x-ox)
if LoadReal(udg_NzLedger,ck,id)>NzClock()+.04 then
return
endif
call SaveReal(udg_NzLedger,ck,id,NzClock()+BlzGetUnitAbilityCooldown(c,id,0))
'''
  for k,(name,shape,ops) in enumerate(kit['moves']):
   body+=('if' if k==0 else 'elseif')+f" id=='{spellid(j,k)}' then\n"
   body+=f'call SetUnitAnimationByIndex(c,{8+k})\ncall QueueUnitAnimation(c,"stand")\ncall NzFx(fx,x,y,.72)\n'
   body+='\n'.join(op(tok)[0] for tok in ops.split())+'\n'
  helper+=jf('CompanyArt'+str(j),'unit c, unit u, integer id, real x, real y',body+'endif\nset v=null')
 conditions='\n'.join(('if' if j==0 else 'elseif')+f" GetUnitTypeId(c)=='{kit['raw']}' then\ncall CompanyArt{j}(c,u,id,x,y)" for j,kit in enumerate(kits))+'\nendif'
 helper+=jf('CompanyCast','unit c, unit u, integer id, real x, real y',conditions)
 s=s.replace('function DepthVictorious takes',helper+'function DepthVictorious takes').replace('    if u==LoadUnitHandle(udg_NzLedger,-7300,6) then',"""    if GetUnitTypeId(u)=='NZ01' and LoadReal(udg_NzLedger,GetHandleId(u),-8103)>NzClock() then
        call RemoveSavedReal(udg_NzLedger,GetHandleId(u),-8103)
        call NzFx("Retinue\\\\NZ01.mdx",GetUnitX(u),GetUnitY(u),2.)
        call NzArea(u,GetUnitX(u),GetUnitY(u),740.,6.,2)
    endif
    if u==LoadUnitHandle(udg_NzLedger,-7300,6) then""".replace('Retinue\\NZ01','Retinue\\\\NZ01'))
 s=s.replace("    elseif CourtSpec(id)>0 then","    elseif id>='Rv00' and id<='RwZZ' then\n        call CompanyCast(c,u,id,x,y)\n        return\n    elseif CourtSpec(id)>0 then")
 s=s.replace('or page>=10 then','or page>=12 then').replace('a>=1000 and a<1010','a>=1000 and a<1012').replace('    call NzButton(d,"Other preparations",1021-section)','    call NzButton(d,LoadStr(udg_NzLedger,raw,111),1011)\n    call NzButton(d,"Personal arts",1010)\n    call NzButton(d,"Other preparations",1021-section)')
 return s
def augment(s):
 # Preserve the barrier and Ainz's existing defenses; interception only applies to damage that passes them.
 old='    local real shield\n    if d>0 and u==gg_unit_U000_0163 then'
 assert old in s
 s=s.replace(old,'    local real shield\n    local unit bodyguard=LoadUnitHandle(udg_NzLedger,k,-8120)\n    local real share\n    if d>0 and u==gg_unit_U000_0163 then')
 at='    if d!=GetEventDamage() then'
 assert s.count(at)==1
 s=s.replace(at,'    if d>0 and bodyguard!=null and bodyguard!=u and GetWidgetLife(bodyguard)>.405 and LoadReal(udg_NzLedger,k,-8121)>NzClock() and IsUnitInRange(u,bodyguard,720.) then\n        set share=RMinBJ(d*.55,RMaxBJ(0.,GetWidgetLife(bodyguard)-1.))\n        call SetWidgetLife(bodyguard,GetWidgetLife(bodyguard)-share)\n        set d=d-share\n    endif\n    set bodyguard=null\n'+at)
 marker='    call CreateQuestBJ(bj_QUESTTYPE_OPT_DISCOVERED,"Nazarick muster rolls"'
 assert s.count(marker)==1
 helptext="Use -summon, select a companion, then use Q/W/E/R for their signature school. B opens twelve pages including a second personal discipline and Personal arts. Narberal marks then discharges. Aura marks prey for her hunting Fenrir. Shalltear consumes blood offerings. Victim releases his death seal when sacrificed. Tsuare prepares a safe room then brings an ally inside. The field guide includes all 44 profiles."
 s=s.replace(marker,'    call CreateQuestBJ(bj_QUESTTYPE_OPT_DISCOVERED,"The court and its allies",'+q(helptext)+','+q(icon(5,0))+')\n'+marker)
 return s

def build():
 objects();s=augment(script());save('war3map.j',enc(s));compilej(outdir/'war3map.j')
 old=readbase('war3map.wct');off=old.index(b'function NzSay');custom=enc(s[s.index('function NzSay '):s.index('function InitCustomTriggers ')].strip())+b'\0';save('war3map.wct',old[:off-4]+i(len(custom))+custom)
 wts=readbase('war3map.wts').decode('utf-8-sig').replace('Overlord - Depths of Nazarick',title)
 save('war3map.wts',b'\xef\xbb\xbf'+enc(wts.replace('Enter the Great Tomb with -tomb.',"Command the court. Each companion begins with a personal four-action kit and an advanced discipline. Enter the Great Tomb with -tomb.")))
 existing=(depth/'list.txt').read_text().splitlines();orig=readbase('war3map.imp');new=[str(p.relative_to(outdir)) for p in sorted(outdir.rglob('*')) if p.is_file() and len(p.relative_to(outdir).parts)>1 and str(p.relative_to(outdir)).lower() not in {n.lower() for n in existing}]
 save('war3map.imp',orig[:4]+i(int.from_bytes(orig[4:8],'little')+len(new))+orig[8:]+b''.join(b'\r'+z(n) for n in new))
 archive=folder/'Court of Nazarick.w3x';shutil.copyfile(base,archive);h=opened(archive,False)
 expand=fn('SFileSetMaxFileCount',c_void_p,c_uint);assert expand(h,4096),get_last_error()
 for p in outdir.rglob('*'):
  if p.is_file():assert add(h,str(p),str(p.relative_to(outdir)).encode(),0x80000200,2,2),(str(p),get_last_error())
 assert cl(h);b=bytearray(archive.read_bytes());end=b.index(0,8)+1;head=z(title)+b[end:end+8];b[8:512]=head+bytes(504-len(head));archive.write_bytes(b)
 h=opened(archive);scratch=folder/'readback';assert extract(h,b'(listfile)',str(scratch),0);entries=scratch.read_text().splitlines();assert set(existing)<=set(entries)
 oldh=opened(base);original=folder/'baseline-entry'
 for n in entries:
  assert extract(h,n.encode(),str(scratch),0),n;p=outdir/n
  if p.is_file():expected=p.read_bytes()
  else:
   assert extract(oldh,n.encode(),str(original),0);expected=original.read_bytes()
  assert scratch.read_bytes()==expected,n
 assert cl(oldh) and cl(h)
 print(len(entries),'archive entries;',archive.stat().st_size,'bytes')
if __name__=='__main__':build()

