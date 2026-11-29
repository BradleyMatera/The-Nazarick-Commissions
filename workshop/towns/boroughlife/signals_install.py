from realm import *
def edit(name,a,b):
 p=work/name;s=p.read_text(encoding='utf8');assert s.count(a)==1,a;p.write_text(s.replace(a,b),encoding='utf8')
edit('craft.py','  m.save()\n for name in farmnames:',"  from signal_gate import finish_gate\n  finish_gate(m,gap,h,work)\n for name in farmnames:")
edit('build.py'," (out/'war3mapUnits.doo').write_bytes",'''  if k==0:spawns[-1]+=f'\\ncall SaveUnitHandle(udg_NzLedger,{-25200-n},75,u)'
 (out/'war3mapUnits.doo').write_bytes''')
edit('runtime.j','        call SaveInteger(udg_NzLedger,b,30,i)','        call SetUnitAnimationByIndex(LoadUnitHandle(udg_NzLedger,b,75),st)\n        call SaveInteger(udg_NzLedger,b,30,i)')
edit('runtime.j','function BLRead takes',r'''function BLFerry takes nothing returns nothing
    local integer n=26
    local integer target
    local integer b
    local unit king=gg_unit_U000_0163
    loop
        set b=-25200-n
        if IsUnitInRangeXY(king,LoadReal(udg_NzLedger,b,100),LoadReal(udg_NzLedger,b,110),900.) and GetWidgetLife(king)>.405 and not IsUnitLoaded(king) then
            set target=54-n
            set b=-25200-target
            call IssueImmediateOrder(king,"stop")
            call SetUnitPosition(king,LoadReal(udg_NzLedger,b,107),LoadReal(udg_NzLedger,b,117))
            call PanCameraToTimedForPlayer(Player(5),GetUnitX(king),GetUnitY(king),.4)
            call NzSay("The crossing ends at "+LoadStr(udg_NzLedger,b,10)+". Use -ferry here to sail back.")
            set king=null
            return
        endif
        exitwhen n==28
        set n=28
    endloop
    call NzSay("The ferry sails from Sea City's Outer Pier and the Dragon Kingdom's Scale Gate. Bring Ainz to either gate.")
    set king=null
endfunction
function BLRead takes''')
edit('build.py','    elseif cmd=="-borough" then','    elseif cmd=="-ferry" then\n        call BLFerry()\n    elseif cmd=="-borough" then')
edit('menu.j','        call BLButton(d,"Read and locate the ward",504)','        call BLButton(d,"Read and locate the ward",504)\n        if n==26 or n==28 then\n            call BLButton(d,"Board the ferry with Ainz",505)\n        endif')
edit('menu.j','    elseif action==504 then','    elseif action==505 then\n        call BLFerry()\n        call DialogDisplay(Player(5),d,false)\n        return\n    elseif action==504 then')
# Keep Python's standard signal module available to the scipy/Pillow stack.

