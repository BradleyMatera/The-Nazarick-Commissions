from sandbox import *
from mpq import *
import subprocess,hashlib,os
from art import ids,at,ut
ref=Path('base')
code=code.replace("    call NzRaise(p,raw,", "    call NzRaise(p,raw,")
# Separate a frozen target's delayed verdict from simple immobilization and leave other sources of suspension intact.
code=code.replace('if LoadReal(udg_NzLedger,k,1)<=NzClock()+.03 then','if HaveSavedReal(udg_NzLedger,k,1) and LoadReal(udg_NzLedger,k,1)<=NzClock()+.03 then')
# Render each map-authored graphic at the spell destination, attached to its real cast event.
artfunc=lookup('NzArtPath','integer id','string','id',[("'"+raw+"'",q('Nazarick\\'+raw+'.mdx')) for raw in ids],'""')
colors=[(185,80,230),(255,95,75),(255,215,120),(150,145,255),(93,210,166),(95,170,255),(168,225,200),(184,150,255),(106,217,235),(230,150,92),(165,186,240),(125,215,145),(100,186,255),(145,228,255),(248,89,60),(242,87,125),(225,178,112),(170,134,242)]
vfxbranches=[]
for j,raw in enumerate(ids):
 col=colors[j//4 if j<40 else 10+(j-40)%8]
 target=books[j//4][1][j%4][2] if j<40 else guard[j-40][3] if j<48 else [0,2,1,1,1,2,0,0][j-48]
 setup= 'set x=GetUnitX(c)\nset y=GetUnitY(c)\n' if target==0 else 'set x=GetUnitX(u)\nset y=GetUnitY(u)\n' if target==1 else ''
 magnitude=2.9 if raw in ('Az20','Az21','Az13') else 1.55 if target==2 else .9
 vfxbranches.append(("'"+raw+"'",setup+f'set scale={magnitude}\nset red={col[0]}\nset green={col[1]}\nset blue={col[2]}'))
artfunc+=func('NzCastArt','unit c, unit u, integer id, real x, real y','local effect e\nlocal timer t\nlocal string path=NzArtPath(id)\nlocal real scale=1\nlocal integer red=255\nlocal integer green=255\nlocal integer blue=255\nif path=="" then\n    return\nendif\n'+branch('id',vfxbranches)+r'''
set e=AddSpecialEffect(path,x,y)
call BlzSetSpecialEffectColor(e,red,green,blue)
call BlzSetSpecialEffectScale(e,scale)
call BlzSetSpecialEffectHeight(e,22)
call BlzPlaySpecialEffect(e,ANIM_TYPE_STAND)
set t=CreateTimer()
call SaveEffectHandle(udg_NzLedger,GetHandleId(t),0,e)
call TimerStart(t,1.25,false,function NzSealEnd)
set e=null
set t=null''')
code=code.replace('function NzCast takes',artfunc+'function NzCast takes')
code=code.replace("if id=='AzBK' then","if id=='AzBK' then",1)
where='    if id==\'Az00\' then\n        call NzDeath'
assert where in code
code=code.replace(where,'''    call NzCastArt(c,u,id,x,y)
    if u!=null then
        set x=GetUnitX(u)
        set y=GetUnitY(u)
    elseif GetSpellTargetX()==0 and GetSpellTargetY()==0 then
        set x=GetUnitX(c)
        set y=GetUnitY(c)
    endif
    if id=='Az20' or id=='Az21' or id=='Az13' then
        call NzOpinion(NzRegion(x,y),48)
    elseif id=='Az30' or id=='Az33' or id=='Az91' and false or id=='Az92' then
        call NzOpinion(NzRegion(x,y),26)
    elseif id=='Ag02' or id=='Am01' then
        call NzOpinion(NzRegion(x,y),-8)
    endif
'''.replace(" or id=='Az91' and false",'')+where)
code=code.replace("    if id=='AzBK' then\n        call NzMenu(1)","    if id=='AzBK' then\n        call NzCastArt(c,null,id,x,y)\n        call NzMenu(1)").replace("    elseif id=='AzGT' then\n        call NzMenu(2)","    elseif id=='AzGT' then\n        call NzCastArt(c,null,id,x,y)\n        call NzMenu(2)")
# Channel can use friendly targeting on diagnostic/healing spells only.
for j,r in enumerate(at[1]):
 codeid=r[1]
 if codeid in ('Az00','Az02','Az11','Az12','Az50','Az51','Az82','Az83','Az93','Am02','Am03','Am04'):
  edit(r,'atar',3,'air,ground,enemy,organic,mechanical,vulnerable,invulnerable',1)
 if codeid=='Az70':edit(r,'atar',3,'air,ground,friend,self,organic,vulnerable,invulnerable',1)
(out/'war3map.w3a').write_bytes(pack(at,True))
def helpquest(title,desc,icon):return 'call CreateQuestBJ(bj_QUESTTYPE_OPT_DISCOVERED,'+q(title)+','+q(desc)+','+q(icon)+')'
start=r'''local trigger cast=CreateTrigger()
local trigger chat=CreateTrigger()
local trigger armor=CreateTrigger()
local trigger click=CreateTrigger()
local dialog d=DialogCreate()
local timer clock=CreateTimer()
set udg_NzLedger=InitHashtable()
call SaveTimerHandle(udg_NzLedger,0,1,clock)
call TimerStart(clock,864000.,false,null)
call SaveDialogHandle(udg_NzLedger,0,30,d)
call TriggerRegisterDialogEvent(click,d)
call TriggerAddAction(click,function NzClick)
call TriggerRegisterAnyUnitEventBJ(cast,EVENT_PLAYER_UNIT_SPELL_EFFECT)
call TriggerAddAction(cast,function NzCast)
call TriggerRegisterPlayerChatEvent(chat,Player(5),"-",false)
call TriggerAddAction(chat,function NzChat)
call TriggerRegisterAnyUnitEventBJ(armor,EVENT_PLAYER_UNIT_DAMAGED)
call TriggerAddAction(armor,function NzArmor)
set cast=CreateTrigger()
call TriggerRegisterAnyUnitEventBJ(cast,EVENT_PLAYER_UNIT_ATTACKED)
call TriggerAddAction(cast,function NzReveal)
set cast=CreateTrigger()
call TriggerRegisterAnyUnitEventBJ(cast,EVENT_PLAYER_UNIT_DEATH)
call TriggerAddAction(cast,function NzWitnessDeath)
call DisableTrigger(gg_trg_rise)
call SetHeroStr(gg_unit_U000_0163,1500,true)
call SetHeroAgi(gg_unit_U000_0163,420,true)
call SetHeroInt(gg_unit_U000_0163,5200,true)
call SetWidgetLife(gg_unit_U000_0163,BlzGetUnitMaxHP(gg_unit_U000_0163))
call SetUnitState(gg_unit_U000_0163,UNIT_STATE_MANA,BlzGetUnitMaxMana(gg_unit_U000_0163))
call NzPage(0)
'''
for j,v in enumerate(existing):start+=f'call SaveUnitHandle(udg_NzLedger,4,{j},gg_unit_{v})\n'
start+=helpquest('The New World | sovereign commands','Play orange for Ainz. Type -ainz to select him or revive him in the throne room. Q/W/E/R cast the current page. B opens the grimoire and V opens the court. Type -book 1 through -book 10 to switch directly. -nazarick opens all commands.','ReplaceableTextures\\CommandButtons\\BTNAzBK.blp')+'\n'
start+=helpquest('Borders and witnesses','The kingdom, empire and lizard tribes still rule their own lands. -atlas moves Ainz and nearby troops. -world reports regional opinion. Super-tier magic alarms nearby settlements. Protect travelers and deliver supplies with -aid to earn volunteers. Look for displaced civilians and armed reinforcements when a region mobilizes.','ReplaceableTextures\\CommandButtons\\BTNAz32.blp')+'\n'
start+=helpquest('Nazarick muster rolls','Use -summon to call any named follower or ally. Existing officers travel to you, and fallen heroes revive. -muster assembles the whole court. -army opens eight troop formations. Regular army gates grant permanent forces. Temporary spell summons show their lifetime on their tooltips.','ReplaceableTextures\\CommandButtons\\BTNAzGT.blp')+'\n'
start+='call NzSeedWorld()\nset cast=null\nset chat=null\nset armor=null\nset click=null\nset d=null\nset clock=null'
code+=func('InitTrig_Nazarick','nothing',start)
hostiles=[codes[i] for i,(name,ic,mode,cd,desc) in enumerate([spell for _,page in books for spell in page]) if mode==1 and name not in ('Life Essence','Greater Lethal')]
is_target=func('NzNeedsEnemy','integer id','return '+' or '.join("id=='"+k+"'" for k in hostiles),'boolean')
code=code.replace('function NzCast takes',is_target+'function NzCast takes').replace("if u!=null and id!='Az63' and id!='Az70' and not NzEnemy(c,u) then","if NzNeedsEnemy(id) and (u==null or not NzEnemy(c,u)) then")
code=code.replace('local unit u=CreateUnit(p,id,x,y,270)','local unit u=CreateUnit(p,id,x,y,270)\n    call UnitAddType(u,UNIT_TYPE_SUMMONED)')
# Give revived Ainz a clear starting focus and orient the player toward the grimoire.
focus=func('NzFocus','nothing','call SelectUnitForPlayerSingle(gg_unit_U000_0163,Player(5))\ncall PanCameraToTimedForPlayer(Player(5),GetUnitX(gg_unit_U000_0163),GetUnitY(gg_unit_U000_0163),.2)\ncall DestroyTimer(GetExpiredTimer())')
code=code.replace('function InitTrig_Nazarick takes',focus+'function InitTrig_Nazarick takes').replace('    call NzSeedWorld()','    call NzSeedWorld()\n    call TimerStart(CreateTimer(),.7,false,function NzFocus)')


economy=r'''function NzSettlement takes integer r, integer home, integer hall, integer barracks, integer worker returns nothing
    local real x=NzRegionX(r)
    local real y=NzRegionY(r)
    local integer n=0
    local player p=Player(home)
    local unit u
    call CreateUnit(p,hall,x-680,y-760,270)
    call CreateUnit(p,barracks,x+730,y-740,270)
    loop
        exitwhen n>=3
        call CreateUnit(p,worker,x-380+n*210,y-490,100)
        set n=n+1
    endloop
    set u=CreateUnit(p,'hkni',x-260,y+430,90)
    call SaveUnitHandle(udg_NzLedger,50+r,22,u)
    set u=null
    set p=null
endfunction
function NzRoute takes integer route, integer a, integer b returns nothing
    local integer k=80+route
    local integer dest=LoadInteger(udg_NzLedger,k,1)
    local unit cart=LoadUnitHandle(udg_NzLedger,k,0)
    local real x
    local real y
    local integer origin
    if cart==null or GetWidgetLife(cart)<=.405 then
        if NzClock()<LoadReal(udg_NzLedger,k,4) then
            return
        endif
        set dest=b
        set cart=CreateUnit(Player(PLAYER_NEUTRAL_PASSIVE),'hbew',NzRegionX(a)+300,NzRegionY(a)+250,90)
        call SaveUnitHandle(udg_NzLedger,k,0,cart)
        call SaveInteger(udg_NzLedger,k,1,dest)
        call SaveReal(udg_NzLedger,k,4,NzClock()+90)
        call SetUnitMoveSpeed(cart,290)
    endif
    set x=NzRegionX(dest)+300
    set y=NzRegionY(dest)+250
    if IsUnitInRangeXY(cart,x,y,520) then
        call SaveInteger(udg_NzLedger,k,5,LoadInteger(udg_NzLedger,k,5)+1)
        call NzOpinion(dest,-4)
        if NzMood(dest)=="welcoming" then
            call SetPlayerState(Player(5),PLAYER_STATE_RESOURCE_GOLD,GetPlayerState(Player(5),PLAYER_STATE_RESOURCE_GOLD)+400)
            call NzSay("A friendly caravan delivered tribute from "+NzRegionName(dest)+".")
        endif
        if dest==a then
            set dest=b
        else
            set dest=a
        endif
        call SaveInteger(udg_NzLedger,k,1,dest)
        set x=NzRegionX(dest)+300
        set y=NzRegionY(dest)+250
    endif
    call IssuePointOrder(cart,"move",x,y)
    set cart=null
endfunction
function NzFrontierTick takes nothing returns nothing
    local integer t=LoadInteger(udg_NzLedger,0,41)
    local integer r=2
    local real x
    local real y
    local unit u
    local integer j
    local integer owner
    local integer raw
    call NzRoute(0,3,5)
    call NzRoute(1,2,4)
    loop
        exitwhen r>=6
        set x=NzRegionX(r)
        set y=NzRegionY(r)
        set u=LoadUnitHandle(udg_NzLedger,50+r,22)
        if u!=null and GetWidgetLife(u)>.405 then
            if ModuloInteger(t,3)==0 then
                call IssuePointOrder(u,"attack",x-650,y+400)
            elseif ModuloInteger(t,3)==1 then
                call IssuePointOrder(u,"attack",x+780,y+400)
            endif
        endif
        set r=r+1
    endloop
    // Six replacement slots per heartland. Survivors retain their positions.
    if ModuloInteger(t,3)==0 then
        set r=0
        loop
            exitwhen r>=3
            if r==0 then
                set x=-11620
                set y=12518
                set raw='hfoo'
                set owner=1
            elseif r==1 then
                set x=-1840
                set y=-3800
                set raw='nchw'
                set owner=2
            else
                set x=5910
                set y=4520
                set raw='ogru'
                set owner=4
            endif
            set j=0
            loop
                exitwhen j>=6
                set u=LoadUnitHandle(udg_NzLedger,100+r,j)
                if u==null or GetWidgetLife(u)<=.405 then
                    set u=CreateUnit(Player(owner),raw,x+80*Cos(j),y+80*Sin(j),270)
                    call SaveUnitHandle(udg_NzLedger,100+r,j,u)
                    call IssuePointOrder(u,"patrol",x+640,y+220)
                endif
                set j=j+1
            endloop
            set r=r+1
        endloop
    endif
    set u=null
endfunction
'''
code=code.replace('function NzPulseWorld takes',economy+'function NzPulseWorld takes')
code=code.replace('call SaveInteger(udg_NzLedger,0,41,tick)','call SaveInteger(udg_NzLedger,0,41,tick)\n    call NzFrontierTick()')
code=code.replace('call TimerStart(CreateTimer(),15,true,function NzPulseWorld)',"""call NzSettlement(2,2,'ogre','obar','opeo')
    call NzSettlement(3,0,'htow','hbar','hpea')
    call NzSettlement(4,2,'nnsg','nnfm','nmpe')
    call NzSettlement(5,0,'hkee','harm','hpea')
    call TimerStart(CreateTimer(),15,true,function NzPulseWorld)""")
code=code.replace('call DisableTrigger(gg_trg_rise)','''call DisableTrigger(gg_trg_rise)
    call DisableTrigger(gg_trg_spawn_random)
    call DisableTrigger(gg_trg_spawn_blue_heroes)
    call DisableTrigger(gg_trg_spawn_random_Crane_village)''')
code=code.replace('call NzSay(NzRegionName(i)+"  |  "+NzMood(i)+" ("+I2S(LoadInteger(udg_NzLedger,50+i,0))+")")','call NzSay(NzRegionName(i)+"  |  "+NzMood(i)+" ("+I2S(LoadInteger(udg_NzLedger,50+i,0))+")")').replace('function NzReport takes nothing returns nothing\n    local integer i=0','function NzReport takes nothing returns nothing\n    local integer i=0\n    call NzSay("Trade convoys arrived: "+I2S(LoadInteger(udg_NzLedger,80,5)+LoadInteger(udg_NzLedger,81,5)))')


code=code.replace("BlzSetUnitSkin(c,'nbld')","BlzSetUnitSkin(c,'NZMM')").replace("call BlzSetUnitSkin(c,'NZMM')","call SaveReal(udg_NzLedger,0,51,BlzGetUnitWeaponRealField(c,UNIT_WEAPON_RF_ATTACK_RANGE,0))\n        call SaveStr(udg_NzLedger,0,52,BlzGetUnitWeaponStringField(c,UNIT_WEAPON_SF_ATTACK_PROJECTILE_ART,0))\n        call BlzSetUnitWeaponRealField(c,UNIT_WEAPON_RF_ATTACK_RANGE,0,150.)\n        call BlzSetUnitWeaponStringField(c,UNIT_WEAPON_SF_ATTACK_PROJECTILE_ART,0,\"\")\n        call BlzSetUnitSkin(c,'NZMM')").replace("call BlzSetUnitSkin(c,'U000')","call BlzSetUnitSkin(c,'U000')\n    call BlzSetUnitWeaponRealField(c,UNIT_WEAPON_RF_ATTACK_RANGE,0,LoadReal(udg_NzLedger,0,51))\n    call BlzSetUnitWeaponStringField(c,UNIT_WEAPON_SF_ATTACK_PROJECTILE_ART,0,LoadStr(udg_NzLedger,0,52))")
# The editor regenerates initialization in trigger-category order. Apply replacements after all GUI triggers have been created.
oldtrigs=['rise','spawn_random','spawn_blue_heroes','spawn_random_Crane_village']
for trig in oldtrigs:
 code=code.replace('    call DisableTrigger(gg_trg_'+trig+')\n','')
needle='function NzFocus takes nothing returns nothing\n'
assert needle in code
code=code.replace(needle,needle+''.join('    call DisableTrigger(gg_trg_'+trig+')\n' for trig in oldtrigs))


code=transform(code)
# Link custom objects, hand-authored models and unique roster palettes.
for raw,name in [('U000','SorcererKing'),('nzD8','DarkYoung'),('nzD7','ElementalSkull'),('N000','BlackWings'),('E003','BloodValkyrie'),('N001','GlacierMarshal')]:
 r=next(r for r in ut[1] if r[1]==raw);dset(r,umdl='Nazarick\\'+name+'.mdx',usca={'U000':1.1,'nzD8':1.6,'nzD7':.78,'N000':1.0,'E003':1.05,'N001':1.28}[raw])
for j,raw in enumerate([v[0] for v in guard]+[f'EM0{j}' for j in range(6)]+[v[0] for v in extras]+[v[0] for v in troops]):
 if raw in ('nzD8','nzD7'):continue
 r=next(r for r in ut[1] if r[1]==raw)
 pal=[(197,170,230),(160,220,156),(148,205,180),(140,209,255),(228,138,130),(242,165,192),(230,212,183),(192,175,130),(170,185,220),(177,219,157),(167,156,237),(179,200,138),(225,190,113),(164,140,202)]
 red,green,blue=pal[j%len(pal)];dset(r,uclr=red,uclg=green,uclb=blue)
def fieldmeta(name):
 rows={};row={}
 for ln in Path(name+'MetaData.slk').read_text(encoding='utf-8-sig').splitlines():
  match=re.match(r'C;X(\d+);(?:Y\d+;)?K(.*)',ln)
  if not match:continue
  col=int(match[1]);val=match[2].strip('"')
  if col==1:row={};rows[val]=row
  row[col]=val
 return rows
def normalize(tables,ability):
 meta=fieldmeta('Ability' if ability else 'Unit')
 for rows in tables:
  for par,raw,mods in rows:
   for j,(key,t,lev,ptr,v,end) in enumerate(mods):
    assert key in meta,(raw,key)
    row=meta[key];typ=row[10 if ability else 8]
    if t in (1,2):t={'unreal':2,'real':1}[typ]
    if ability:ptr=int(row.get(6,0))
    mods[j]=(key,t,lev,ptr,v,end)
obj('Hpal','NZMM',dict(unam='Momon',upro='Momon',upru=1,umdl='Nazarick\\DarkWarrior.mdx',usca=1.08))
normalize(at,True)
normalize(ut,False)
(out/'war3map.w3a').write_bytes(pack(at,True))


(out/'war3map.w3u').write_bytes(pack(ut))
# Rewrite the six original maid placement types while retaining their creation IDs and GUI references.
units=bytearray((ref/'war3mapUnits.doo').read_bytes());jass=(ref/'war3map.j').read_text(encoding='utf-8-sig')
wtg=(ref/'war3map.wtg').read_bytes()
for j,new in enumerate(existing[9:]):
 old='E005_'+new[-4:];x=float(re.search(r'set gg_unit_'+old+r" = CreateUnit\( p, 'E005', ([-\d.]+)",jass)[1])
 matches=[a.start() for a in re.finditer(b'E005',units) if abs(struct.unpack_from('<f',units,a.start()+8)[0]-x)<.1]
 assert len(matches)==1,(old,x,matches)
 o=matches[0];units[o:o+4]=new[:4].encode()
 jass=jass.replace("set gg_unit_"+old+" = CreateUnit( p, 'E005'", "set gg_unit_"+new+" = CreateUnit( p, '"+new[:4]+"'").replace('gg_unit_'+old,'gg_unit_'+new)
 wtg=wtg.replace(old.encode(),new.encode())
(out/'war3mapUnits.doo').write_bytes(units)
# WTG v7 globals and custom-text trigger, WCT v1 editor source.
assert wtg[81:89]==i(0)+i(44)
wtg=wtg[:81]+i(1)+z('NzLedger')+z('hashtable')+i(1)+i(0)+i(1)+i(0)+z('')+i(45)+wtg[89:]+z('Nazarick')+z('Sovereign sandbox systems')+struct.pack('<7i',0,1,1,0,0,2,0)
(out/'war3map.wtg').write_bytes(wtg)
wct=(ref/'war3map.wct').read_bytes();o=wct.index(b'\0',4)+5;assert wct[o:o+4]==i(44)
srcj=code.replace('\n','\r\n').encode()+b'\0';(out/'war3map.wct').write_bytes(wct[:o]+i(45)+wct[o+4:]+i(len(srcj))+srcj)
jass=jass.replace('globals\n','globals\n    hashtable udg_NzLedger = null\n    trigger gg_trg_Nazarick = null\n',1).replace('function InitCustomTriggers takes',code+'\nfunction InitCustomTriggers takes').replace('call InitTrig_ally_teal_Copy(  )','call InitTrig_ally_teal_Copy(  )\n    call InitTrig_Nazarick()')
jass=re.sub(r'(?<![-\d])13568\.0 - GetCameraMargin','29952.0 - GetCameraMargin',jass);jass=jass.replace('13312.0 - GetCameraMargin','29696.0 - GetCameraMargin')
(out/'war3map.j').write_text(jass,encoding='utf-8')
title='Overlord - Sovereign of Nazarick'
wts=(ref/'war3map.wts').read_text(encoding='utf-8-sig')
entries={4:'Royal Footman',16:'The Great Tomb of Nazarick',17:title,19:'An open New World before the conquest of Re-Estize. Choose orange to play Ainz. Prepare forty spells, call Nazarick through gates, and decide how independent settlements remember you.',30:'Sorcerer King of Nazarick. Open the grimoire with B and the court with V.',32:'Sorcerer King',36:'Guardian Overseer',37:'Beast Tamer',38:'Aura Bella Fiora',39:'Keeper of the Sixth Floor',40:'Mare Bello Fiore',41:'Guardian of the Fifth Floor',43:'Guardian of the Seventh Floor',45:'Bloody Valkyrie',47:'Treasury Guardian',48:"Pandora's Actor",49:'Butler of Nazarick',51:'Dragon Kingdom Champion',52:'Border Champion',56:'The Great Tomb of Nazarick',57:'Before the Conquest',58:'Re-Estize still rules. The roads carry merchants, the forests shelter raiders, and the royal army gathers on the plains. Choose orange to play Ainz. Open F9 for controls.\\n\\nOriginal map by King Fitjo.',61:'The kingdom still stands. Type -ainz to select the Sorcerer King. B opens his grimoire, V opens Nazarick, and -atlas opens a gate to the frontier. Press F9 for commands.'}
for k,v in entries.items():
 wts,count=re.subn(r'(?ms)(^STRING '+str(k)+r'\n(?:^//[^\n]*\n)*\{\n).*?(\n\})',lambda m:m[1]+v.replace('\\n','\n')+m[2],wts,count=1);assert count,k
wts=wts.replace('spawn undead army to do your evil deeds.','raise a mixed Death Legion around Ainz.')
(out/'war3map.wts').write_text(wts,encoding='utf-8-sig')
assets=sorted(str(f.relative_to(out)) for f in out.rglob('*') if f.is_file() and len(f.relative_to(out).parts)>1 and f.relative_to(out).parts[0]!='war3mapImported')
imp=(ref/'war3map.imp').read_bytes();(out/'war3map.imp').write_bytes(imp[:4]+i(2+len(assets))+imp[8:]+b''.join(b'\r'+z(path) for path in assets))
def build(path,folder):
 shutil.copyfile(src,path);h=opened(path,False)
 assert fn('SFileSetMaxFileCount',c_void_p,c_uint)(h,1024),get_last_error()
 for f in folder.rglob('*'):
  if f.is_file():
   n=str(f.relative_to(folder))
   assert add(h,str(f.resolve()),n.encode(),0x80000200,2,2),(n,get_last_error())
 assert cl(h),get_last_error()
 b=bytearray(path.read_bytes());o=b.index(0,8);end=o+1+8;new=z(title)+b[o+1:end];b[8:512]=new+bytes(504-len(new));path.write_bytes(b)
def verify(path):
 check=Path('verify');check.mkdir(exist_ok=True);h=opened(path);orig=set((ref/'list').read_text().splitlines());files={str(f.relative_to(out)) for f in out.rglob('*') if f.is_file()}
 for n in orig|files:
  dest=check/'entry';assert extract(h,n.encode(),str(dest.resolve()),0),n
  expect=(out if n in files else ref)/n;assert dest.read_bytes()==expect.read_bytes(),n
 cl(h);print('Verified',len(orig|files),'archive entries.')
if __name__=='__main__':
 build(root/'Sovereign.w3x',out);verify(root/'Sovereign.w3x')








