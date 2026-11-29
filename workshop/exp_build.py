from retinue_build import replace,changefn,spellid,kits,members,jf,q,opened,cl,extract,add,enc,i,z,compilej,root,shutil,hashlib,base,re
from pathlib import Path
import struct,math
out=root/'expedition'
src=base.with_name('Overlord - The Living Court.w3x')
assert hashlib.sha256(src.read_bytes()).hexdigest()=='5acfe3e2bdb7cfc8a0466ee0dc41a96c44a3d6f94870e2fbcc343bef60da794a'
title='Overlord - The Field Companies'
arc=out/(title+'.w3x')
teams={1:[1,9,10,16,19,20,22,23,32,33,34,39,40,41,42],2:[3,4,7,17,19,25,28,29,30,31,33,41],3:[5,6,7,8,11,12,13,18,19,20,21,24,34,35,36,37,38,40,44],4:[2,14,15,22,24,25,26,27,28,32,34,38,39,42,43,44]}
def integrate(s):
 marks=(out/'marks.j').read_text()
 a=s.index('function CompanyField takes');b=s.index('function CompanyCast takes',a)
 core=s[a:b].replace('call SaveReal(udg_NzLedger,GetHandleId(c),GetHandleId(v),NzClock()+amount)','call MarchTag(c,v,amount)')
 core=re.sub(r'call SaveReal\(udg_NzLedger,ck,GetHandleId\(u\),NzClock\(\)\+([\d.]+)\)',r'call MarchTag(c,u,\1)',core)
 core=core.replace('LoadReal(udg_NzLedger,ck,GetHandleId(u))>NzClock()','MarchMarked(c,u)').replace('call RemoveSavedReal(udg_NzLedger,ck,GetHandleId(u))','call MarchSpend(c,u)')
 s=s[:a]+marks+'\n\n'+core+s[b:]
 s=changefn(s,'EntThink','LoadReal(udg_NzLedger,GetHandleId(c),GetHandleId(foe))>NzClock() then\n                set score=score+65','MarchMarked(c,foe) then\n                set score=score+65')
 # Triage, purging and mana care receive their own decision rules on both personal folios.
 for index,kit in enumerate(kits):
  for slot,(name,shape,ops) in enumerate(kit['moves']):
   tags=set(t.split(':')[0] for t in ops.split())
   if tags & {'anchor','relief','recall','stores'}:continue
   if 'triage' in tags:role,w=13,80
   elif 'manaone' in tags and 'heal' not in tags:role,w=14,80
   elif tags=={'sight'}:role,w=15,24
   elif 'unsummon' in tags:role,w=12,96
   elif 'purge' in tags and 'heal' in tags:role,w=16,84
   else:continue
   meta={'a':2,'t':2,'p':1,'s':0}[shape]*10000+role*100+w
   head=f"call SaveInteger(udg_NzLedger,'{kit['raw']}',{200+(slot if slot<4 else slot+40)},"
   s=changefn(s,'CourtLoad'+str(index+1),re.search(re.escape(head)+r'\d+\)',s)[0],head+str(meta)+')')
 s=changefn(s,'EntThink','    local unit wounded=null','    local unit depleted=null\n    local real lowestMana=.60\n    local unit sick=null\n    local unit wounded=null')
 s=changefn(s,'EntThink','                    if hp<worst then','''                    if BlzGetUnitMaxMana(u)>0 and GetUnitState(u,UNIT_STATE_MANA)/BlzGetUnitMaxMana(u)<lowestMana then
                        set lowestMana=GetUnitState(u,UNIT_STATE_MANA)/BlzGetUnitMaxMana(u)
                        set depleted=u
                    endif
                    if UnitCountBuffsEx(u,false,true,true,true,false,true,false)>0 then
                        set sick=u
                    endif
                    if hp<worst then''')
 s=changefn(s,'EntThink','            if role==1 then','''            if role==13 then
                set target=wounded
                if wounded==null then
                    set score=0
                elseif worst<.4 then
                    set score=160
                endif
            elseif role==14 then
                set target=depleted
                if depleted==null then
                    set score=0
                endif
            elseif role==16 then
                set target=wounded
                if sick!=null then
                    set target=sick
                    set score=135
                elseif wounded==null then
                    set score=0
                endif
            elseif role==15 then
                if foe==null or LoadReal(udg_NzLedger,-9583,GetHandleId(foe))>NzClock() then
                    set score=0
                endif
            elseif role==1 then''')
 s=changefn(s,'EntThink','    if ok then','''    if ok then
        if ModuloInteger(LoadInteger(udg_NzLedger,raw,200+page*4+bestSlot)/100,100)==15 then
            call SaveReal(udg_NzLedger,-9583,GetHandleId(winner),NzClock()+8.)
        endif''')
 adventurers=re.findall(r'IssuePointOrderLocBJ\( (gg_unit_\w+), "attack"',s[s.index('function Trig_adventuring_Func001002 '):s.index('function Trig_adventuring_Func011002002 ')])
 assert len(adventurers)==10
 patrol=jf('MarchRoam','unit u',"""local integer district=0
if GetWidgetLife(u)>.405 and GetOwningPlayer(u)!=Player(5) and GetOwningPlayer(u)!=Player(PLAYER_NEUTRAL_PASSIVE) then
    set district=GetRandomInt(0,14)
    call IssuePointOrder(u,"attack",NzRegionX(district)+GetRandomReal(-480.,480.),NzRegionY(district)+GetRandomReal(-480.,480.))
endif""")+jf('MarchAdventurers','nothing','\n'.join('call MarchRoam('+u+')' for u in adventurers))
 s=replace(s,'function NzFocus takes',patrol+'function NzFocus takes')
 s=changefn(s,'NzFocus','    call DisableTrigger(gg_trg_give_ainz_gold)','    call DisableTrigger(gg_trg_adventuring)\n    call TimerStart(CreateTimer(),30.,true,function MarchAdventurers)\n    call DisableTrigger(gg_trg_give_ainz_gold)')
 jobs=(out/'jobs.j').read_text()
 brief=['Bring Enri, Jugem, the kitchen staff or another defender.','Bring a lake chieftain, a healer or Cocytus.','Bring Sebas, Tsuare, Hilma or a household escort.','Bring a beast tamer, scout, guide or woodsman.']
 seed=[]
 for line in (out/"dispatches.txt").read_text(encoding="utf8").splitlines():
  index,dispatch=line.split("|",1);seed.append(f"call SaveStr(udg_NzLedger,-9647,{index},{q(dispatch)})")
 for n,team in teams.items():
  seed.append('call SaveStr(udg_NzLedger,'+str(-9600-n)+',8,'+q(brief[n-1])+')')
  for j in team:seed.append(f'call SaveBoolean(udg_NzLedger,{-9650-n},{j},true)')
 s=replace(s,'function NzChat takes',jobs+'\n'+jf('MarchRoles','nothing','\n'.join(seed))+'function NzChat takes')
 s=changefn(s,'NzChat','    if s=="-escort" then','''    if s=="-posts" or s=="-orders" then
        call MarchStatus()
    elseif s=="-operation" then
        call MarchStart(MarchSite(NzRegion(GetUnitX(gg_unit_U000_0163),GetUnitY(gg_unit_U000_0163))))
    elseif s=="-withdraw" then
        if LoadInteger(udg_NzLedger,-9600,0)>0 then
            call MarchCleanup(LoadInteger(udg_NzLedger,-9600,0))
            call NzSay("The company has withdrawn. You can return to the post later.")
        endif
    elseif s=="-escort" then''')
 s=changefn(s,'WorldAudience','    if LoadInteger','    if LoadInteger(udg_NzLedger,GetHandleId(u),-9600)>0 then\n        call MarchStart(LoadInteger(udg_NzLedger,GetHandleId(u),-9600))\n    elseif LoadInteger')
 s=changefn(s,'InitTrig_Nazarick','    call EnvSeed()',r'''    call EnvSeed()
    call MarchRoles()
    call MarchSiteSeed()
    call TimerStart(CreateTimer(),1.5,true,function MarchPulse)
    call CreateQuestBJ(bj_QUESTTYPE_OPT_DISCOVERED,"Four field companies","Visit Carne, the Great Lake, Re-Estize or the Great Forest of Tob. Select the field post or type -operation with Ainz and a suitable companion nearby. Follow the minimap signal. Use -orders for the active objective and -withdraw to regroup.","ReplaceableTextures\\CommandButtons\\BTNSelectHeroOn.blp")''')
 return s
def ground(data,s):
 b=bytearray(data);off=13
 for _ in range(2):off+=4+4*struct.unpack_from('<I',b,off)[0]
 w,h,ox,oy=struct.unpack_from('<IIff',b,off);off+=16
 assert len(b)==off+w*h*7
 coords=lambda axis: list(map(float,re.findall(r'return (-?\d+)\.',re.search(r'function NzRegion'+axis+r' takes.*?endfunction',s,re.S)[0])))
 xs,ys=coords('X'),coords('Y')
 for region,points,dirt in [(0,[(370,250),(760,135),(1150,400)],1),(4,[(370,250),(740,405),(1320,450)],2),(6,[(370,250),(-420,115),(-1310,470)],6),(2,[(370,250),(1190,420),(600,1260),(-720,850)],15)]:
  for (ax,ay),(bx,by) in zip(points,points[1:]):
   dx,dy=bx-ax,by-ay
   for j in range(0,math.ceil(math.hypot(dx,dy)/40)+1):
    t=min(1.,j*40/math.hypot(dx,dy));x=xs[region]+ax+t*dx;y=ys[region]+ay+t*dy
    for tx in range(round((x-ox)/128)-1,round((x-ox)/128)+2):
     for ty in range(round((y-oy)/128)-1,round((y-oy)/128)+2):
      p=off+7*(ty*w+tx)+4
      if math.hypot(ox+tx*128-x,oy+ty*128-y)<115 and not b[p]&64:b[p]=(b[p]&240)|dirt
 return bytes(b)
def build():
 a=opened(src);scratch=out/'extract.tmp';inputs={}
 for n in ['war3map.j','war3map.wct','war3map.wts','war3map.w3e']:
  assert extract(a,n.encode(),str(scratch),0);inputs[n]=scratch.read_bytes()
 assert cl(a)
 s=integrate(inputs['war3map.j'].decode().replace('\r',''))
 block=enc(s[s.index('function NzSay '):s.index('function InitCustomTriggers ')].strip())+b'\0'
 wct=inputs['war3map.wct'];off=wct.index(b'function NzSay')
 edits={'war3map.j':enc(s),'war3map.wct':wct[:off-4]+i(len(block))+block,'war3map.w3e':ground(inputs['war3map.w3e'],s),'war3map.wts':inputs['war3map.wts'].replace(b'Overlord - The Living Court',title.encode())}
 for n,data in edits.items():(out/n).write_bytes(data)
 compilej(out/'war3map.j');shutil.copyfile(src,arc);a=opened(arc,False)
 for n in edits:assert add(a,str(out/n),n.encode(),0x80000200,2,2)
 assert cl(a)
 b=bytearray(arc.read_bytes());end=b.index(0,8)+1;head=z(title)+b[end:end+8];b[8:512]=head+bytes(504-len(head));arc.write_bytes(b)
 a=opened(arc)
 for n,data in edits.items():assert extract(a,n.encode(),str(scratch),0) and scratch.read_bytes()==data
 assert cl(a)
if __name__=='__main__':
 build()
 from exp_assets import models,pack
 models();pack()
