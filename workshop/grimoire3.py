from courtlib import *
from copy import deepcopy
pages=[
('Arcane assault',[('Fireball','point',4,'A fireball hits a 480-radius area for 5,800 damage after half a second.'),('Hell Flame','foe',8,'Burn one target for 3,100 damage three times. The fire follows its target.'),('Thousand Bone Lance','point',9,'A fan of five bone-lance volleys strikes targets up to 1,400 away. Each impact deals 2,100 damage.'),('Astral Smite','foe',6,'Strike one enemy for 8,600 damage. The impact ignores ordinary armor.')]),
('Undead sovereignty',[('Create Low-Tier Undead','point',5,'Call eight skeletal archers for 45 seconds.'),('Undead Domination','foe',14,'Permanently claim a living, nonhero undead enemy of level 12 or lower.'),('Create Fortress','point',35,'Raise a temporary fortified gatehouse with four towers and an open gate for 60 seconds.'),('Death Knight Vanguard','point',17,'Call four Death Knights and six skeletal guards for 55 seconds.')]),
('Divination and preparation',[('Message','self',1,'Contact the council in the nearest region. Hear its current needs and attitude from afar.'),('Remote Viewing','point',10,'Reveal a 1,200-radius area for 28 seconds at up to 12,000 range.'),('Mana Essence','any',1,'Inspect a target’s current and maximum mana and identify its owner.'),('Greater Magic Caster Weapon','self',28,'Add 3,500 base attack damage to Ainz for 16 seconds.')])]
raws=[f'AX{j}{k}' for j in range(3) for k in range(4)]
def objects():
 a=parse((out/'war3map.w3a').read_bytes(),True);am={r[1]:r for r in a[1]}
 for j,(_,ss) in enumerate(pages):
  for k,(name,shape,cd,desc) in enumerate(ss):
   p,_,mods=am[{'self':'Az01','point':'Az13','foe':'Az00','any':'Az63'}[shape]];row=p,raws[j*4+k],deepcopy(mods);a[1].append(row)
   order={'self':['thunderclap','roar','howlofterror','fanofknives'],'point':['flamestrike','blizzard','shockwave','rainoffire'],'foe':['acidbomb','thunderbolt','doom','chainlightning'],'any':['acidbomb','thunderbolt','doom','chainlightning']}[shape][k]
   for key,typ,value,level,ptr in [('anam',3,name,0,0),('atp1',3,name+' ['+'QWER'[k]+']',1,0),('aub1',3,desc+f'|n|cffffd277{cd} sec recovery|r',1,0),('Ncl6',3,order,1,6),('ahky',3,'QWER'[k],0,0),('abpx',0,k,0,0),('acdn',2,cd,1,0),('aran',2,12000 if name=='Remote Viewing' else 1800,1,0),('aart',3,'ReplaceableTextures\\CommandButtons\\BTNAz'+str((j*3+k)%10)+str(k)+'.blp',0,0)]:patchrow(row,key,typ,value,level,ptr)
 emit('war3map.w3a',pack(a,True))
def apply(s):
 for n,(page,ss) in enumerate(pages):
  for k,(name,shape,cd,desc) in enumerate(ss):
   raw=raws[n*4+k];s=s.replace('function NzRaw takes integer i returns integer\n','function NzRaw takes integer i returns integer\n    if i=='+str(40+n*4+k)+" then\n        return '"+raw+"'\n    endif\n")
   s=s.replace('function NzCooldown takes integer id returns real\n','function NzCooldown takes integer id returns real\n    if id=='+repr(raw)+' then\n        return '+str(cd)+'.\n    endif\n')
 s=s.replace('call NzButton(d,"Previous pages",1)',''.join(f'call NzButton(d,{q(page)},{110+j})\n        ' for j,(page,_) in enumerate(pages))+'call NzButton(d,"Previous pages",1)').replace('pages IX - X','pages IX - XIII').replace('a>=100 and a<110','a>=100 and a<113').replace('page<=10 then','page<=13 then').replace('-book 10 to switch','-book 13 to switch')
 s=s.replace('function NzCast takes',jf('SovereignWeaponEnd','nothing','local unit c=gg_unit_U000_0163\ncall BlzSetUnitBaseDamage(c,BlzGetUnitBaseDamage(c,0)-3500,0)\ncall DestroyTimer(GetExpiredTimer())\nset c=null')+'function NzCast takes')
 a=s.index("    if id=='Az00' then",s.index('function NzCast takes'));b=a+len("    if id=='Az00' then")
 block=r'''    if id=='AX00' then
        call NzQueue(c,null,x,y,480.,5800.,0,"Abilities\\Spells\\Other\\Incinerate\\FireLordDeathExplode.mdl",2.4,.5)
    elseif id=='AX01' then
        set i=0
        loop
            exitwhen i>=3
            call NzQueue(c,u,x,y,0.,3100.,0,"Abilities\\Spells\\Human\\FlameStrike\\FlameStrike1.mdl",1.2,.1+i*.8)
            set i=i+1
        endloop
    elseif id=='AX02' then
        set a=Atan2(y-GetUnitY(c),x-GetUnitX(c))
        set i=-2
        loop
            exitwhen i>2
            call NzLine(c,GetUnitX(c)+300*Cos(a+.16*i),GetUnitY(c)+300*Sin(a+.16*i),1400.,190.,2100.,"Abilities\\Spells\\Undead\\Impale\\ImpaleHitTarget.mdl")
            set i=i+1
        endloop
    elseif id=='AX03' then
        call NzQueue(c,u,x,y,0.,8600.,0,"Abilities\\Spells\\Human\\HolyBolt\\HolyBoltSpecialArt.mdl",2.6,.1)
    elseif id=='AX10' then
        call NzFormation(GetOwningPlayer(c),'nzD4',8,x,y,195.,45.)
    elseif id=='AX11' then
        if IsUnitType(u,UNIT_TYPE_UNDEAD) and not IsUnitType(u,UNIT_TYPE_HERO) and not IsUnitType(u,UNIT_TYPE_STRUCTURE) and GetUnitLevel(u)<=12 then
            call SetUnitOwner(u,GetOwningPlayer(c),true)
            call NzFx("Abilities\\Spells\\Undead\\DarkRitual\\DarkRitualTarget.mdl",x,y,1.6)
        else
            call NzSay("This creature resists undead domination.")
        endif
    elseif id=='AX12' then
        if not IsTerrainPathable(x,y,PATHING_TYPE_WALKABILITY) then
            call NzRaise(GetOwningPlayer(c),'hkee',x,y+300.,60.)
            call NzRaise(GetOwningPlayer(c),'hgtw',x-420.,y+330.,60.)
            call NzRaise(GetOwningPlayer(c),'hgtw',x+420.,y+330.,60.)
            call NzRaise(GetOwningPlayer(c),'hgtw',x-420.,y-330.,60.)
            call NzRaise(GetOwningPlayer(c),'hgtw',x+420.,y-330.,60.)
        endif
    elseif id=='AX13' then
        call NzFormation(GetOwningPlayer(c),'nzD1',4,x,y,110.,55.)
        call NzFormation(GetOwningPlayer(c),'nzDB',6,x,y,240.,55.)
    elseif id=='AX20' then
        set i=NzRegion(x,y)
        if i>=0 then
            call NzSay(WorldSpeaker(i)+": "+WorldConcern(i)+" Relations are "+NzMood(i)+".")
        else
            call NzSay("No council responds from the wilderness.")
        endif
    elseif id=='AX21' then
        call CourtTemp(c,0,28.,x,y)
    elseif id=='AX22' then
        call NzSay(GetUnitName(u)+" | "+GetPlayerName(GetOwningPlayer(u))+" | Mana "+I2S(R2I(GetUnitState(u,UNIT_STATE_MANA)))+" / "+I2S(BlzGetUnitMaxMana(u)))
    elseif id=='AX23' then
        call BlzSetUnitBaseDamage(c,BlzGetUnitBaseDamage(c,0)+3500,0)
        call TimerStart(CreateTimer(),16.,false,function SovereignWeaponEnd)
    elseif id=='Az00' then'''
 s=s[:a]+block+s[b:]
 return s

