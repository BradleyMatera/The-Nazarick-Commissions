from copy import deepcopy
# The two columns specify the command-card actions. Summons identify an actual
# registered unit; others use the caster's target point and faction relationships.
sheet="""nzB1|Call Archangel Flame:sE29|Scripture protection:ward
nzB2|Twin stilettos:cross|Martial acceleration:step
nzB3|Crypt sentinels:uske|Negative energy wave:drain
nzB6|Infernal wall:fire|Demon's command:ward
sE00|Summon crown guards:sE31|King's protection:ward
sE01|Evacuate the street:ward|Distribute provisions:heal
sE02|Press the levy:sE27|Vanguard charge:step
sE03|Raeven's retainers:sE26|Hold the reserve:ward
sE04|Noble levy:sE27|Break their formation:impact
sE05|Beast tattoos:ward|Concentrated fist:impact
sE06|Phantom double:veil|Concealed blade:cross
sE07|Dancing scimitars:cross|Blade orbit:impact
sE08|Undead frost:ice|Grave siphon:drain
sE09|Vacuum slash:cross|Sword guard:ward
sE10|Poisoned point:drain|Fencer's lunge:step
sE11|Call a bodyguard:sE24|Buy safe passage:veil
sE12|Summon skeleton:uske|Negative energy burst:drain
sE13|Bone spear:shot|Lifeless guard:ward
sE14|Tribal rush:step|Reed spear thrust:cross
sE15|Marsh renewal:heal|Reed ward:ward
sE16|Many-headed strike:cross|Marsh surge:impact
sE17|Muster infantry:sE18|Direct the reserve:ward
sE18|Shield wall:ward|Shield impact:impact
sE19|Sacred defense:ward|Field remedy:heal
sE20|Lance charge:step|Trampling hooves:impact
sE21|Pack rush:step|Pinning jaws:ice
sE22|Bombardment salvo:fire|Arcane volley:shot
sE23|Concealed approach:veil|Silent crosscut:cross
sE24|Hooked axe:cross|Bodyguard's stand:ward
sE25|Longbow volley:shot|Pinning arrows:ice
sE26|Armored charge:step|Imperial shield:ward
sE27|Close ranks:ward|Pike thrust:cross
sE28|Scripture bolt:shot|Field benediction:heal
sE29|Flaming sword:fire|Angelic guard:ward
sE30|Radiant judgment:shot|Protection prayer:ward
sE31|Synchronized advance:step|Captain's guard:ward
sE32|Tribal challenge:ward|Chieftain's blow:impact
sE33|Brace the road:ward|Cavalry counter:cross"""
from province_reserves import actions as reserve_actions
sheet+="\n"+reserve_actions
arts={}
modes=['cross','step','ward','heal','impact','drain','veil','ice','shot','fire','muster']
icons='BTNCriticalStrike BTNBlink BTNDefend BTNHeal BTNWarStomp BTNDeathPact BTNMirrorImage BTNFrostNova BTNMagicMissile BTNImmolation BTNCallToArms'.split()
fx='tU09V0 tU10V1 tU16V1 tU03V0 tU19V0 NZ15V1 tU29V1 NZ15V0 tU05V0 E002V0 tU12V0'.split()
tips=['Strike twice at the chosen point.','Close the distance and strike at the destination.','Shield allies inside the chosen area for eight seconds.','Restore health to allies in the area.','Hit a wide area with a single impact.','Strike foes in the area and heal the caster for each hit.','Shield the caster and leave a non-attacking decoy for five seconds.','Hinder nearby foes for two seconds.','Send a volley through three points along the firing line.','Scorch a line across the chosen area.','Muster one allied reinforcement for 20 seconds.']
for line in sheet.splitlines():
 raw,*actions=line.split('|');arts[raw]=[v.rsplit(':',1) for v in actions]
def spells(raw):
 base=list(arts).index(raw)*2
 return [('Pf%02d'%v if v<100 else 'Pg%02d'%(v-100)) for v in (base,base+1)]
def objects(data,units):
 from province_game import getval,patchrow
 # The original city commands used the editor's neutral data pointer for
 # Channel's base order. Store that field in DataF so both native orders work.
 for _,key,mods in data[1]:
  if key[:2] in ('tA','tD') and key[2:].isdigit():
   mods[:]=[(f,t,l,6 if f=='Ncl6' else ptr,val,base) for f,t,l,ptr,val,base in mods]
 source=next(r[2] for r in data[1] if r[1]=='tA00');existing={r[1] for r in data[1]}
 for raw,pair in arts.items():
  ids=spells(raw)
  old=getval(units[raw],'uabi');patchrow(units[raw],'uabi',3,','.join([x for x in [old,*ids] if x]))
  for k,((label,mode),sk) in enumerate(zip(pair,ids)):
   assert sk not in existing
   n=modes.index(mode) if mode in modes else len(modes)-1
   row=('ANcl',sk,deepcopy(source));data[1].append(row)
   for fld,t,val,lvl in [('anam',3,label,0),('atp1',3,label,1),('aub1',3,label+' — '+tips[n]+' Cooldown '+str(9+4*k)+' seconds.',1),('acdn',2,float(9+4*k),1),('Ncl2',0,2,1),('Ncl3',0,1,1),('Ncl1',2,0.,1),('aran',2,650.,1),('Ncl6',3,('flamestrike','blizzard')[k],1),('aart',3,'ReplaceableTextures\\CommandButtons\\'+icons[n]+'.blp',0),('ahky',3,'QW'[k],0),('abpx',0,k,0),('abpy',0,2,0)]:
    patchrow(row,fld,t,val,lvl,int(fld[3]) if fld.startswith("Ncl") else 0)
def register(raw,pos):
 if raw not in arts:return []
 out=[]
 for slot,((label,mode),sk) in enumerate(zip(arts[raw],spells(raw))):
  m=modes.index(mode) if mode in modes else 10
  out.extend([f"    call SaveInteger(udg_NzLedger,-22410-{slot},{pos},'{sk}')",f"    call SaveInteger(udg_NzLedger,'{sk}',-22425,{m})",f"    call SaveInteger(udg_NzLedger,'{sk}',-22427,{slot})",'    call SaveStr(udg_NzLedger,'+"'"+sk+"',-22426,"+'"Cast\\\\'+fx[m]+'.mdx")'])
  if m==10:out.append(f"    call SaveInteger(udg_NzLedger,'{sk}',-22428,'{mode}')")
 return out
runtime=r'''function ProvinceImpact takes unit c,integer sk,real x,real y returns nothing
    local integer m=LoadInteger(udg_NzLedger,sk,-22425)
    local string fx=LoadStr(udg_NzLedger,sk,-22426)
    local integer slot=LoadInteger(udg_NzLedger,sk,-22427)
    local real angle=Atan2(y-GetUnitY(c),x-GetUnitX(c))
    local real strength=520.+100.*I2R(slot)+.8*BlzGetUnitBaseDamage(c,0)
    local real ox
    local real oy
    local integer j=0
    local integer hits
    local unit decoy
    call SetUnitAnimationByIndex(c,17+slot)
    call QueueUnitAnimation(c,"stand")
    call SaveInteger(udg_NzLedger,GetHandleId(c),sk,1+LoadInteger(udg_NzLedger,GetHandleId(c),sk))
    call NzFx(fx,x,y,.9)
    if m==2 or m==3 then
        call NzArea(c,x,y,280.,strength*1.6,IntegerTertiaryOp(m==2,7,1))
    elseif m==10 then
        call NzRaise(GetOwningPlayer(c),LoadInteger(udg_NzLedger,sk,-22428),x,y,20.)
    elseif m==6 then
        call CompanyWard(c,strength*1.5)
        set decoy=NzRaise(GetOwningPlayer(c),'hfoo',x,y,5.)
        call BlzSetUnitSkin(decoy,GetUnitTypeId(c))
        call BlzSetUnitWeaponBooleanField(decoy,UNIT_WEAPON_BF_ATTACKS_ENABLED,0,false)
        call SetUnitVertexColor(decoy,180,162,208,180)
        set decoy=null
        call NzFx(fx,GetUnitX(c),GetUnitY(c),1.05)
    elseif m==1 then
        if not IsTerrainPathable(x,y,PATHING_TYPE_WALKABILITY) then
            call SetUnitPosition(c,x,y)
        endif
        call NzArea(c,x,y,190.,strength,0)
    elseif m==5 then
        set hits=NzArea(c,x,y,230.,strength,0)
        call SetWidgetLife(c,GetWidgetLife(c)+I2R(hits)*(.26*strength))
    elseif m==7 then
        call NzArea(c,x,y,230.,2.,2)
    elseif m==4 then
        call NzArea(c,x,y,290.,strength*1.22,0)
    else
        loop
            exitwhen j>=IntegerTertiaryOp(m==0,2,3)
            if m==0 then
                set ox=x+Cos(angle+1.57)*(j*2.-1.)*65.
                set oy=y+Sin(angle+1.57)*(j*2.-1.)*65.
            else
                set ox=x+Cos(angle)*(j-1)*115.
                set oy=y+Sin(angle)*(j-1)*115.
            endif
            call NzFx(fx,ox,oy,.7)
            call NzArea(c,ox,oy,145.,strength*.52,0)
            set j=j+1
        endloop
    endif
endfunction
'''

