from courtlib import *
from landmarks3 import marks
from regions3 import sites
def updateguide():
 p=Path('guide3.template');s=p.read_text(encoding='utf-8-sig');s=s.replace('</div></section>\n<section id="markets">','</div><h3>Landmarks and field work</h3><p>Use <code>-sites</code> in a district to ping its landmarks. Bring Ainz within 850 range and select the building, then speak with the attendant. Services recover after sixty seconds.</p><div class="regions">'+''.join(f'<details><summary>{name}<small>{sites[r][0]}</small></summary><p>{who}. {desc}</p></details>' for r,dx,dy,name,parent,who,desc in marks)+'</div></section>\n<section id="markets">');p.write_text(s,encoding='utf8')
def audit():
 text=Path('audit3.py').read_text(encoding='utf-8-sig');a=text.index('    call AuditLog("geography"')
 text=text[:a]+'''    set i=0
    loop
        exitwhen i>=13
        set u=LoadUnitHandle(udg_NzLedger,667,i)
        if GetUnitTypeId(u)==0 or LoadInteger(udg_NzLedger,GetHandleId(u),668)!=i+1 then
            set errors=errors+" landmark"+I2S(i)
        endif
        set i=i+1
    endloop
    call SetUnitPosition(c,PlaceX(3)+180.,PlaceY(3))
    call PlaceVisit(3,true)
    set u=LoadUnitHandle(udg_NzLedger,667,203)
    set gold=GetPlayerState(Player(5),PLAYER_STATE_RESOURCE_GOLD)
    call UnitDamageTarget(c,u,1000000.,true,false,ATTACK_TYPE_CHAOS,DAMAGE_TYPE_UNIVERSAL,null)
    if GetPlayerState(Player(5),PLAYER_STATE_RESOURCE_GOLD)<gold+450 then
        set errors=errors+" guild-bounty"
    endif
    call SetUnitPosition(c,PlaceX(5)+160.,PlaceY(5))
    set tier=LoadInteger(udg_NzLedger,54,31)
    call PlaceVisit(5,true)
    if LoadInteger(udg_NzLedger,54,31)!=tier+4 then
        set errors=errors+" fisheries"
    endif
    call NzGate(c,NzRegionX(7),NzRegionY(7),false)
'''+text[a:]
 Path('proof3.py').write_text(text,encoding='utf8')
if __name__=='__main__':updateguide();audit()

