from company_build import *
from roster3 import abilities
destdir=root/'retinue'
source=base.with_name('Overlord - Court of Nazarick.w3x')
assert hashlib.sha256(source.read_bytes()).hexdigest()=='c78e0f456458fa27d3897f93514d7eaf9ad086e4c225b6433e87c4025d50666e'
edition='Overlord - The Living Court'
archive=destdir/(edition+'.w3x')
def part(name):return (destdir/name).read_text(encoding='utf8').strip()+'\n\n'
def replace(s,a,b):
 assert s.count(a)==1,(a[:80],s.count(a));return s.replace(a,b)
def changefn(s,name,before,after):
 m=re.search(r'(?ms)^function '+name+r' takes .*?^endfunction',s);assert m
 return s[:m.start()]+replace(m[0],before,after)+s[m.end():]
def posture(names,shape):
 names=set(names)
 if names&{'sacrifice','recall','relief','stores','anchor','home','return','walk','patrol','report'}:return 0,0
 if names&{'heal','triage','regen','cleanse','fieldkit','camp','fieldheal','renew'}:return 1,88
 if names&{'bodyguard','barrier','cover','ward','rescue'}:return 2,82
 if 'marked' in names:return 4,35
 if 'offering' in names:return 7,78
 if 'harvest' in names:return 8,34
 if 'hound' in names:return 11,75
 if 'kneel' in names or 'mantra' in names:return 10,72
 if names&{'tag','tagarea'}:return 3,80
 if names&{'bind','chill','cripple','root'}:return 9,65
 if names&{'ring','draw','burn','hitarea','delay','line','rain','field','twinbolt','chain','slam','pull','leech'}:return 5,54
 if 'sight' in names:return 0,24
 if names&{'selfward','brace','veil','armdeath'}:return 6,75
 if 'unsummon' in names:return 12,70
 if names&{'offering','company','sentries','goblins','brood','sentrygob','fiends','double','wolf','guards','swarm','bones','echo','goblin'}:return 0,48
 if names&{'flurry','hit','shove','drain','dart','siphon','double','execute','push','bleed','dispel','taunt','packorder'}:return 0,45
 return 0,0
def init_arts(s):
 for j,kit in enumerate(kits):
  raw=kit['raw'];lines=[]
  for k,(title,shape,ops) in enumerate(kit['moves']):
   role,weight=posture([t.split(':')[0] for t in ops.split()],shape)
   if j==5 and k==0:weight=54
   if j==7 and k in (0,4):role,weight=2,48 # named Ainz is a valid model
   if j==0 and k==0:role,weight=2,96
   if j==10 and k in (1,2):weight=48
   typ={'s':0,'p':1,'a':2,'t':2}[shape]
   meta=typ*10000+role*100+weight if weight else 0
   lines.append(f"call SaveInteger(udg_NzLedger,'{raw}',{200+(k if k<4 else 40+k)},{meta})")
  for pg,(_,ids) in enumerate(members[j]['pages']):
   for slot,id in enumerate(ids):
    d=abilities[id];shape={'self':0,'point':1,'ally':2,'any':2,'foe':2}[d['target']];role,w=posture([d['mech']],shape)
    if w>0:lines.append(f"call SaveInteger(udg_NzLedger,'{raw}',{200+(40 if pg==0 else pg*4)+slot},{shape*10000+role*100+w})")
  s=changefn(s,'CourtLoad'+str(j+1),'endfunction','\n'.join('    '+l for l in lines)+'\nendfunction')
 return s
def program(s):
 s=init_arts(s)
 esc=part('escort.j')
 # Join is also used by the existing summon and revive entry point.
 join=re.search(r'(?ms)^function EntJoin takes .*?^endfunction\n\n',esc)[0]
 s=replace(s,'function NzRecall takes',join+'function NzRecall takes')
 s=changefn(s,'NzRecall','    if not mass then','    call EntJoin(i,true)\n    if not mass then')
 s=replace(s,'function NzChat takes',esc.replace(join,'')+'function NzChat takes')
 civic=part('councils.j');calls=[];r=-1;p=0
 for line in (destdir/'voices.tsv').read_text(encoding='utf8').splitlines():
  if '|' not in line:r+=1;p=0;continue
  n,sign,voice=line.split('|');v=int(n)*(1 if sign=='-' else -1)
  calls+= [f'call SaveInteger(udg_NzLedger,{-9090-r},{p},{v})',f'call SaveStr(udg_NzLedger,{-9120-r},{n},{q(voice)})'];p+=1;assert p<=8
 assert r==14
 civic+=jf('EnvSeed','nothing','\n'.join(calls))
 for name in ['NzAid','NzWitnessDeath']:
  block=re.search(r'(?ms)^function '+name+r' takes .*?^endfunction\n',s)[0];s=s.replace(block,'');civic+=block+'\n'
 s=replace(s,'function WorldCouncil takes',civic+'function WorldCouncil takes')
 s=changefn(s,'NzAid','call NzOpinion(r,-24)','call NzOpinion(r,-24)\n        call EnvEvent(c,GetUnitX(c),GetUnitY(c),1)')
 s=changefn(s,'NzWitnessDeath','call NzOpinion(r,22)','call NzOpinion(r,22)\n            if LoadInteger(udg_NzLedger,GetHandleId(u),588)>0 then\n                call EnvEvent(killer,GetUnitX(u),GetUnitY(u),4)\n            endif')
 s=changefn(s,'NzWitnessDeath','call NzOpinion(r,-7)','call NzOpinion(r,-7)\n            call EnvEvent(killer,GetUnitX(u),GetUnitY(u),5)')
 s=changefn(s,'WorldCouncil','    elseif act==0 then','    elseif (act==902 or act==905) and EnvTerms(r)=="export restrictions" then\n        call NzSay(WorldSpeaker(r)+": The seat has suspended new charters and exports. We still accept aid and incoming supplies.")\n    elseif act==0 then')
 s=changefn(s,'WorldCouncil','+" | Stores "+I2S(stock)','+" | Stores "+I2S(stock)+"|n"+EnvTerms(r)')
 s=changefn(s,'WorldCouncil','call NzSay("Shipment received.','if EnvTerms(r)=="preferred traders" then\n                call SetPlayerState(Player(5),PLAYER_STATE_RESOURCE_GOLD,GetPlayerState(Player(5),PLAYER_STATE_RESOURCE_GOLD)+150)\n                call NzSay("Preferred suppliers receive a 150 gold premium.")\n            endif\n            call EnvEvent(c,GetUnitX(c),GetUnitY(c),2)\n            call NzSay("Shipment received.')
 s=changefn(s,'WorldCouncil','call NzOpinion(r,36)','call EnvEvent(c,GetUnitX(c),GetUnitY(c),3)\n            call NzOpinion(r,36)')
 s=changefn(s,'WorldAudience','        call WorldCouncil(0)','        call EnvVoice(LoadInteger(udg_NzLedger,GetHandleId(u),588)-1,u)\n        call WorldCouncil(0)')
 s=changefn(s,'NzChat','    if s=="-tomb" then','    if s=="-escort" then\n        call EntCompany(true)\n    elseif s=="-standdown" then\n        call EntCompany(false)\n    elseif s=="-standing" then\n        call EnvReport(NzRegion(GetUnitX(gg_unit_U000_0163),GetUnitY(gg_unit_U000_0163)))\n    elseif s=="-tomb" then')
 s=changefn(s,'NzCast','    local real a\n','    local real a\n    local real before=GetWidgetLife(u)\n    local integer stock\n    local integer district\n')
 hazard=[];supply=[]
 for j,k in enumerate(kits):
  for i,(_,_,ops) in enumerate(k['moves']):
   ts={t.split(':')[0] for t in ops.split()}
   if ts&{'kneel','sacrifice','fiends','burn','ring'}:hazard.append(spellid(j,i))
   if 'stores' in ts:supply.append(spellid(j,i))
 def isid(ids):return ' or '.join("id=='"+v+"'" for v in ids)
 s=changefn(s,'NzCast','        call CompanyCast(c,u,id,x,y)','''        if u!=null then
            set x=GetUnitX(u)
            set y=GetUnitY(u)
        elseif x==0 and y==0 then
            set x=GetUnitX(c)
            set y=GetUnitY(c)
        endif
        set district=NzRegion(x,y)
        set stock=LoadInteger(udg_NzLedger,50+district,31)
        call CompanyCast(c,u,id,x,y)
        if u!=null and GetWidgetLife(u)>before+5. and IsUnitAlly(u,GetOwningPlayer(c)) then
            call EnvEvent(c,x,y,6)
        elseif '''+isid(hazard)+''' then
            call EnvEvent(c,x,y,7)
        elseif ('''+isid(supply)+''') and district>=0 and LoadInteger(udg_NzLedger,50+district,31)>stock then
            call EnvEvent(c,x,y,8)
        endif''')
 s=changefn(s,'NzCast','        call NzOpinion(NzRegion(x,y),48)','        call NzOpinion(NzRegion(x,y),48)\n        call EnvEvent(c,x,y,7)')
 s=changefn(s,'NzCast','        call NzOpinion(NzRegion(x,y),26)','        call NzOpinion(NzRegion(x,y),26)\n        call EnvEvent(c,x,y,7)')
 s=replace(s,'function NzCast takes nothing returns nothing','function EntResolveSpell takes nothing returns nothing')
 s=replace(s,'function WorldAudience takes',jf('NzCast','nothing',"""local boolean previous=LoadBoolean(udg_NzLedger,-9060,0)
call SaveBoolean(udg_NzLedger,-9060,0,true)
call EntResolveSpell()
call SaveBoolean(udg_NzLedger,-9060,0,previous)""")+'function WorldAudience takes')
 s=changefn(s,'InitTrig_Nazarick','    call DepthSeed()','''    call DepthSeed()
    call EnvSeed()
    set cast=CreateTrigger()
    call TriggerRegisterPlayerUnitEvent(cast,Player(5),EVENT_PLAYER_UNIT_ISSUED_ORDER,null)
    call TriggerRegisterPlayerUnitEvent(cast,Player(5),EVENT_PLAYER_UNIT_ISSUED_POINT_ORDER,null)
    call TriggerRegisterPlayerUnitEvent(cast,Player(5),EVENT_PLAYER_UNIT_ISSUED_TARGET_ORDER,null)
    call TriggerAddAction(cast,function EntOrders)
    set cast=CreateTrigger()
    call TriggerRegisterPlayerUnitEvent(cast,Player(5),EVENT_PLAYER_UNIT_DAMAGED,null)
    call TriggerAddAction(cast,function EntDamage)
    call TimerStart(CreateTimer(),.20,true,function EntTick)
    call TimerStart(CreateTimer(),2.5,true,function EnvVisit)
    call CreateQuestBJ(bj_QUESTTYPE_OPT_DISCOVERED,"The living court","Summon a companion or right-click Ainz to escort him. -escort calls nearby roster members into formation. Hold, Stop or a ground movement order detaches that companion; -standdown detaches everyone. Followers cast from their equipped folio. Residents recognize visible visitors and remember witnessed deeds. Select a resident or use -standing to read trade terms and the latest court dispatch.","ReplaceableTextures\\\\CommandButtons\\\\BTNCourtN000.blp")'''.replace('ReplaceableTextures\\CommandButtons\\BTN','ReplaceableTextures\\\\CommandButtons\\\\BTN'))
 return s
def run():
 h=opened(source);scratch=destdir/'input';files={}
 for n in ['war3map.j','war3map.wct','war3map.wts']:
  assert extract(h,n.encode(),str(scratch),0);files[n]=scratch.read_bytes()
 assert cl(h)
 s=program(files['war3map.j'].decode('utf8').replace('\r',''))
 old=files['war3map.wct'];off=old.index(b'function NzSay');custom=enc(s[s.index('function NzSay '):s.index('function InitCustomTriggers ')].strip())+b'\0'
 edits={'war3map.j':enc(s),'war3map.wct':old[:off-4]+i(len(custom))+custom,'war3map.wts':files['war3map.wts'].replace(b'Overlord - Court of Nazarick',edition.encode())}
 for name,data in edits.items():(destdir/name).write_bytes(data)
 compilej(destdir/'war3map.j');shutil.copyfile(source,archive);h=opened(archive,False)
 for name in edits:assert add(h,str(destdir/name),name.encode(),0x80000200,2,2)
 assert cl(h);b=bytearray(archive.read_bytes());end=b.index(0,8)+1;head=z(edition)+b[end:end+8];b[8:512]=head+bytes(504-len(head));archive.write_bytes(b)
 h=opened(archive)
 for n,val in edits.items():
  assert extract(h,n.encode(),str(scratch),0) and scratch.read_bytes()==val
 assert cl(h)
if __name__=='__main__':run()

