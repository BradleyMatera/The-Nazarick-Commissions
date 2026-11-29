from roster3 import *
from frontier3 import jf,q
def decision(name,key,items,ret,miss):
 def sub(vals,level):
  pad='    '*level
  if len(vals)<=6:return '\n'.join(pad+('if' if j==0 else 'elseif')+' '+key+'=='+k+' then\n'+pad+'    return '+str(v) for j,(k,v) in enumerate(vals))+'\n'+pad+'endif'
  c=len(vals)//2
  return pad+'if '+key+'<'+vals[c][0]+' then\n'+sub(vals[:c],level+1)+'\n'+pad+'else\n'+sub(vals[c:],level+1)+'\n'+pad+'endif'
 return jf(name,'integer '+key,sub(items,0)+'\nreturn '+miss,ret)
mechs=list(types);mk=lambda v:"'"+v+"'"
def apply(s):
 out=decision('CourtMember','raw',sorted((mk(m['raw']),i+1) for i,m in enumerate(members)),'integer','0')
 out+=decision('CourtSpec','raw',sorted((mk(a),str(100000*(1+mechs.index(v['mech']))+v['p'])) for a,v in abilities.items()),'integer','0')
 out+=decision('CourtFamily','raw',sorted((mk(a),mk(v['family'])) for a,v in abilities.items() if a!=v['family']),'integer','raw')
 # Save four ability IDs to per-character page tables, once per unit type, on demand.
 for j,m in enumerate(members):
  init=[]
  for pg,(title,ids) in enumerate(m['pages']):
   init.append('call SaveStr(udg_NzLedger,'+mk(m['raw'])+f',{100+pg},'+q(title)+')')
   init+=['call SaveInteger(udg_NzLedger,'+mk(m['raw'])+f',{4*pg+i},'+mk(raw)+')' for i,raw in enumerate(ids)]
  out+=jf('CourtLoad'+str(j+1),'nothing','\n'.join(init))
 out+=jf('CourtEquip','unit c, integer page',r'''local integer k=GetHandleId(c)
local integer raw=GetUnitTypeId(c)
local integer old=LoadInteger(udg_NzLedger,k,610)
local integer i=0
local integer id
local integer family
local real remain
if CourtMember(raw)==0 or page<0 or page>=10 then
    return
endif
if not HaveSavedInteger(udg_NzLedger,raw,0) then
    call ExecuteFunc("CourtLoad"+I2S(CourtMember(raw)))
endif
loop
    exitwhen i==4
    call UnitRemoveAbility(c,LoadInteger(udg_NzLedger,raw,old*4+i))
    set i=i+1
endloop
set i=0
loop
    exitwhen i==4
    set id=LoadInteger(udg_NzLedger,raw,page*4+i)
    call UnitAddAbility(c,id)
    set family=CourtFamily(id)
    set remain=LoadReal(udg_NzLedger,k,family)-NzClock()
    if remain>.01 then
        call BlzStartUnitAbilityCooldown(c,id,remain)
    endif
    set i=i+1
endloop
call SaveInteger(udg_NzLedger,k,610,page)''')
 out+=jf('CourtTempEnd','nothing',r'''local timer t=GetExpiredTimer()
local integer key=GetHandleId(t)
local unit u=LoadUnitHandle(udg_NzLedger,key,0)
local integer opt=LoadInteger(udg_NzLedger,key,1)
local fogmodifier fog
if opt==0 then
    set fog=LoadFogModifierHandle(udg_NzLedger,key,2)
    call FogModifierStop(fog)
    call DestroyFogModifier(fog)
elseif NzClock()+.03>=LoadReal(udg_NzLedger,GetHandleId(u),630+opt) then
    if opt==1 then
        call SetUnitMoveSpeed(u,LoadReal(udg_NzLedger,GetHandleId(u),636))
    elseif opt==2 then
        call UnitRemoveAbility(u,'Agho')
    else
        call BlzSetUnitSkin(u,GetUnitTypeId(u))
        call BlzSetUnitBaseDamage(u,LoadInteger(udg_NzLedger,GetHandleId(u),637),0)
    endif
endif
call FlushChildHashtable(udg_NzLedger,key)
call DestroyTimer(t)
set t=null
set u=null
set fog=null''')+jf('CourtTemp','unit u, integer opt, real seconds, real x, real y',r'''local timer t=CreateTimer()
local integer key=GetHandleId(t)
local fogmodifier fog
call SaveUnitHandle(udg_NzLedger,key,0,u)
call SaveInteger(udg_NzLedger,key,1,opt)
if opt==0 then
    set fog=CreateFogModifierRadius(GetOwningPlayer(u),FOG_OF_WAR_VISIBLE,x,y,1200.,true,false)
    call FogModifierStart(fog)
    call SaveFogModifierHandle(udg_NzLedger,key,2,fog)
else
    call SaveReal(udg_NzLedger,GetHandleId(u),630+opt,NzClock()+seconds)
endif
call TimerStart(t,seconds,false,function CourtTempEnd)
set t=null
set fog=null''')
 out+=jf('CourtFolio','unit c, integer group',r'''local integer raw=GetUnitTypeId(c)
local integer i=group*5
local dialog d=LoadDialogHandle(udg_NzLedger,0,30)
if CourtMember(raw)==0 then
    return
endif
if not HaveSavedInteger(udg_NzLedger,raw,0) then
    call ExecuteFunc("CourtLoad"+I2S(CourtMember(raw)))
endif
call SaveUnitHandle(udg_NzLedger,0,610,c)
call DialogClear(d)
call FlushChildHashtable(udg_NzLedger,7)
call DialogSetMessage(d,NzName(CourtMember(raw))+" | Character folio")
loop
    exitwhen i>=5+5*group
    call NzButton(d,LoadStr(udg_NzLedger,raw,100+i),1000+i)
    set i=i+1
endloop
call NzButton(d,"Other preparations",1021-group)
call NzButton(d,"Close",0)
call DialogDisplay(Player(5),d,true)
set d=null''')
 FX=r'Abilities\Spells\Human\ThunderClap\ThunderClapCaster.mdl'
 fxs={'heal':r'Abilities\Spells\Items\AIhe\AIheTarget.mdl','chain':r'Abilities\Spells\Orc\LightningBolt\LightningBoltMissile.mdl','bleed':r'Objects\Spawnmodels\Human\HumanBlood\HumanBloodSmall0.mdl','field':r'Abilities\Spells\Human\FlameStrike\FlameStrike1.mdl','swarm':r'Abilities\Spells\Undead\CarrionSwarm\CarrionSwarmDamage.mdl','veil':r'Abilities\Spells\NightElf\Blink\BlinkTarget.mdl','ward':r'Abilities\Spells\Human\DivineShield\DivineShieldTarget.mdl','line':r'Abilities\Spells\Orc\WarStomp\WarStompCaster.mdl','dart':r'Abilities\Weapons\Rifle\RifleImpact.mdl','root':r'Abilities\Spells\NightElf\EntanglingRoots\EntanglingRootsTarget.mdl'}
 cases={}
 def put(k,b):cases[k]=b
 for mech,mode,rad in [('ward',7,480),('root',2,340),('slam',0,420),('heal',1,450),('pull',3,520)]:put(mech,f'call NzArea(c,x,y,{rad},p,{mode})')
 put('dart','call NzStrike(c,u,p)');put('line','call NzLine(c,x,y,900.,240.,p,fx)')
 put('execute','if GetWidgetLife(u)<BlzGetUnitMaxHP(u)*.25 then\n    call NzSentence(c,u,false)\nelse\n    call NzStrike(c,u,p)\nendif')
 put('chain','call NzFork(c,u,p)');put('step','if not IsTerrainPathable(x,y,PATHING_TYPE_WALKABILITY) then\n    call SetUnitPosition(c,x,y)\nendif')
 for k,ct,rad,mode,tm in [('rain',3,420,0,'.7'),('field',3,380,0,'.8'),('fieldheal',3,420,1,'.9'),('camp',4,390,1,'2.'),('renew',2,400,1,'2.')]:
  put(k,'loop\n    exitwhen i>='+('p' if k=='camp' else str(ct))+'\n    call NzQueue(c,null,x,y,'+str(rad)+('+110.*i' if k=='field' else '')+','+('600' if k=='camp' else 'p')+','+str(mode)+',fx,1.2,.01+i*'+tm+')\n    set i=i+1\nendloop')
 for k,unit,life in [('wolf','nzDF',28),('guards','nzD2',30),('bones','nzDB',28),('swarm','ucs1',25),('goblin','nzDD',35)]:
  if k=='guards':body="set summon='hfoo'\nif GetUnitTypeId(c)=='E002' then\n    set summon='nzDC'\nelseif GetUnitTypeId(c)=='NZ0S' then\n    set summon='nzDD'\nendif"
  else:body=f"set summon='{unit}'"
  put(k,body+f'\ncall NzFormation(GetOwningPlayer(c),summon,p,x,y,135.,{life}.)'+("\ncall NzRaise(GetOwningPlayer(c),'nzDE',x,y,35.)" if k=='goblin' else ''))
 area=lambda cond,lines:'set g=CreateGroup()\ncall GroupEnumUnitsInRange(g,x,y,520.,null)\nloop\n    set v=FirstOfGroup(g)\n    exitwhen v==null\n    call GroupRemoveUnit(g,v)\n    if '+cond+' then\n        '+lines.replace('\n','\n        ')+'\n    endif\nendloop\ncall DestroyGroup(g)'
 put('haste',area('IsUnitAlly(v,GetOwningPlayer(c)) and not IsUnitType(v,UNIT_TYPE_STRUCTURE)','if LoadReal(udg_NzLedger,GetHandleId(v),631)<=NzClock() then\n    call SaveReal(udg_NzLedger,GetHandleId(v),636,GetUnitMoveSpeed(v))\nendif\ncall SetUnitMoveSpeed(v,p)\ncall CourtTemp(v,1,7.,x,y)'))
 put('mana',area('IsUnitAlly(v,GetOwningPlayer(c))','call SetUnitState(v,UNIT_STATE_MANA,GetUnitState(v,UNIT_STATE_MANA)+p)'))
 put('cleanse','call UnitRemoveBuffs(u,false,true)\ncall SetWidgetLife(u,GetWidgetLife(u)+p)')
 put('siphon','set val=GetWidgetLife(u)\ncall NzStrike(c,u,p)\ncall SetWidgetLife(c,GetWidgetLife(c)+RMaxBJ(0.,val-GetWidgetLife(u)))')
 put('veil',"call UnitAddAbility(c,'Agho')\ncall CourtTemp(c,2,p,x,y)")
 for k in ('scout','watch'):put(k,'call CourtTemp(c,0,p,x,y)')
 for k in ('read','mark'):put(k,'call NzSay(GetUnitName(u)+" | Life "+I2S(R2I(GetWidgetLife(u)))+" | Mana "+I2S(R2I(GetUnitState(u,UNIT_STATE_MANA))))\nset i=LoadInteger(udg_NzLedger,GetHandleId(u),588)-1\nif i>=0 then\n    call NzSay(NzRegionName(i)+" | "+NzMood(i))\nendif')
 put('dispel','if NzEnemy(c,u) then\n    call UnitRemoveBuffs(u,true,false)\n    if IsUnitType(u,UNIT_TYPE_SUMMONED) then\n        call NzStrike(c,u,p)\n    endif\nelse\n    call UnitRemoveBuffs(u,false,true)\nendif')
 put('home','call SetUnitPosition(c,GetUnitX(gg_unit_U000_0163)+160.,GetUnitY(gg_unit_U000_0163))')
 for k,count in [('bleed',3),('double',2)]:put(k,f'loop\n    exitwhen i>={count}\n    call NzQueue(c,u,x,y,0,p,0,fx,1.,.01+i*'+('.7' if k=='bleed' else '.22')+')\n    set i=i+1\nendloop')
 put('relief','call NzOpinion(NzRegion(x,y),-p)');put('report','call NzReport()')
 put('echo',"set v=NzRaise(GetOwningPlayer(c),GetUnitTypeId(c),x+150,y,p)\ncall BlzSetUnitBaseDamage(v,R2I(BlzGetUnitBaseDamage(c,0)*.75),0)\ncall SetUnitVertexColor(v,190,210,255,205)\ncall UnitRemoveAbility(v,'CFlb')\nloop\n    exitwhen i>=4\n    call UnitRemoveAbility(v,LoadInteger(udg_NzLedger,GetUnitTypeId(c),i))\n    set i=i+1\nendloop")
 put('mantra',area('NzEnemy(c,v) and not IsUnitType(v,UNIT_TYPE_HERO) and not IsUnitType(v,UNIT_TYPE_STRUCTURE) and GetUnitLevel(v)<8','call NzFreeze(v,p)'))
 put('copy',"if CourtMember(GetUnitTypeId(u))>0 or u==gg_unit_U000_0163 then\n    if LoadReal(udg_NzLedger,k,633)<=NzClock() then\n        call SaveInteger(udg_NzLedger,k,637,BlzGetUnitBaseDamage(c,0))\n    endif\n    call BlzSetUnitSkin(c,BlzGetUnitSkin(u))\n    call BlzSetUnitBaseDamage(c,R2I(BlzGetUnitBaseDamage(u,0)*.8),0)\n    call CourtTemp(c,3,p,x,y)\nendif")
 for k,order in [('walk','move'),('patrol','patrol')]:put(k,'call IssuePointOrder(c,"'+order+'",x,y)')
 for k,t in [('brace','c'),('cover','u')]:put(k,f'call SaveReal(udg_NzLedger,GetHandleId({t}),8,NzClock()+8.)\ncall SaveReal(udg_NzLedger,GetHandleId({t}),9,p)')
 put('rescue','call SetUnitPosition(c,x+85,y)\ncall SetWidgetLife(u,GetWidgetLife(u)+p)');put('return','call IssuePointOrder(c,"move",GetUnitX(gg_unit_U000_0163),GetUnitY(gg_unit_U000_0163))')
 put('fieldkit','call SetWidgetLife(u,GetWidgetLife(u)+p)');put('push','call NzStrike(c,u,p)\nset val=Atan2(y-GetUnitY(c),x-GetUnitX(c))\nif not IsUnitType(u,UNIT_TYPE_STRUCTURE) and not IsTerrainPathable(x+260*Cos(val),y+260*Sin(val),PATHING_TYPE_WALKABILITY) then\n    call SetUnitPosition(u,x+260*Cos(val),y+260*Sin(val))\nendif')
 assert set(cases)==set(mechs),set(mechs)-set(cases)
 body=r'''local integer k=GetHandleId(c)
local integer spec=CourtSpec(id)
local integer mech=spec/100000
local integer p=spec-mech*100000
local real val
local integer i=0
local integer summon
local unit v
local group g
local string fx=FX
local integer family=CourtFamily(id)
if u!=null then
    set x=GetUnitX(u)
    set y=GetUnitY(u)
elseif x==0 and y==0 then
    set x=GetUnitX(c)
    set y=GetUnitY(c)
endif
if not HaveSavedInteger(udg_NzLedger,GetUnitTypeId(c),0) then
    call ExecuteFunc("CourtLoad"+I2S(CourtMember(GetUnitTypeId(c))))
endif
if NzClock()+.02<LoadReal(udg_NzLedger,k,family) then
    return
endif
call SaveReal(udg_NzLedger,k,family,NzClock()+BlzGetUnitAbilityCooldown(c,id,0))
'''.replace('=FX','='+q(FX))
 # Character-specific effects override category art for the creatures, clerics, guns and mages.
 for n,(me,path) in enumerate(fxs.items()):body+=('if' if not n else 'elseif')+f' mech=={mechs.index(me)+1} then\n    set fx='+q(path)+'\n'
 body+='endif\n'
 for n,(raw,fx) in enumerate({'E003':r'Abilities\Spells\Undead\VampiricAura\VampiricAuraTarget.mdl','E001':r'Abilities\Spells\NightElf\Tranquility\TranquilityTarget.mdl','N001':r'Abilities\Spells\Undead\FrostNova\FrostNovaTarget.mdl','EM02':r'Abilities\Spells\Other\Monsoon\MonsoonBoltTarget.mdl','EM03':r'Abilities\Weapons\Rifle\RifleImpact.mdl','EM04':r'Abilities\Weapons\ChimaeraAcidMissile\ChimaeraAcidMissile.mdl','EM05':r'Abilities\Spells\Undead\CarrionSwarm\CarrionSwarmDamage.mdl'}.items()):body+=('if' if not n else 'elseif')+" GetUnitTypeId(c)=='"+raw+"' then\n    set fx="+q(fx)+'\n'
 body+='endif\ncall NzFx(fx,x,y,1.)\n'
 for n,me in enumerate(mechs):body+=('if' if not n else 'elseif')+f' mech=={n+1} then\n    '+cases[me].replace('\n','\n    ')+'\n'
 out+=jf('CourtAct','unit c, unit u, integer id, real x, real y',body+'endif\nset v=null\nset g=null')
 s=s.replace('function NzClick takes',out+'function NzClick takes').replace('if a>=901 and','if a>=1000 and a<1010 then\n        call CourtEquip(LoadUnitHandle(udg_NzLedger,0,610),a-1000)\n    elseif a==1020 or a==1021 then\n        call CourtFolio(LoadUnitHandle(udg_NzLedger,0,610),a-1020)\n    elseif a>=901 and')
 s=s.replace("if id=='AzBK' then\n        call NzCastArt","if id=='CFlb' then\n        call CourtFolio(c,0)\n        return\n    elseif CourtSpec(id)>0 then\n        call CourtAct(c,u,id,x,y)\n        return\n    elseif id=='AzBK' then\n        call NzCastArt")
 return s

