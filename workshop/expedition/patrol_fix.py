from pathlib import Path
r=Path(__file__).resolve().parent
p=r.parent/'exp_build.py';s=p.read_text();at=" jobs=(out/'jobs.j').read_text()"
edit=''' adventurers=re.findall(r'IssuePointOrderLocBJ\\( (gg_unit_\\w+), "attack"',s[s.index('function Trig_adventuring_Func001002 '):s.index('function Trig_adventuring_Func011002002 ')])
 assert len(adventurers)==10
 patrol=jf('MarchRoam','unit u',"""local integer district=0
if GetWidgetLife(u)>.405 and GetOwningPlayer(u)!=Player(5) and GetOwningPlayer(u)!=Player(PLAYER_NEUTRAL_PASSIVE) then
    set district=GetRandomInt(0,14)
    call IssuePointOrder(u,"attack",NzRegionX(district)+GetRandomReal(-480.,480.),NzRegionY(district)+GetRandomReal(-480.,480.))
endif""")+jf('MarchAdventurers','nothing','\\\\n'.join('call MarchRoam('+u+')' for u in adventurers))
 s=replace(s,'function NzFocus takes',patrol+'function NzFocus takes')
 s=changefn(s,'NzFocus','    call DisableTrigger(gg_trg_give_ainz_gold)','    call DisableTrigger(gg_trg_adventuring)\\\\n    call TimerStart(CreateTimer(),30.,true,function MarchAdventurers)\\\\n    call DisableTrigger(gg_trg_give_ainz_gold)')
'''
s=s.replace(at,edit+at);p.write_text(s)

