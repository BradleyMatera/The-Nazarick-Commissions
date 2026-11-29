from pathlib import Path
root=Path(__file__).resolve().parent
p=root/'councils.j'
s=p.read_text()
a=s.index('function EnvWitness')
b=s.index('// Direct',a)
s=s[:a]+s[a:b].replace('    if r<0 then','    local unit found=null\n    local real nearest=1250.*1250.\n    local real dx\n    local real dy\n    local real d\n    if r<0 then').replace('        if GetWidgetLife(u)>.405 and IsUnitInRangeXY(u,x,y,1250.) then\n            return u\n        endif','        if GetWidgetLife(u)>.405 then\n            set dx=GetUnitX(u)-x\n            set dy=GetUnitY(u)-y\n            set d=dx*dx+dy*dy\n            if d<=nearest then\n                set nearest=d\n                set found=u\n            endif\n        endif').replace('    return null\nendfunction','    return found\nendfunction')+s[b:]
p.write_text(s)
p=root/'escort.j'
s=p.read_text().replace('call SaveUnitHandle(udg_NzLedger,-9065,0,target)','call SaveUnitHandle(udg_NzLedger,-9065,1,target)').replace('call SaveReal(udg_NzLedger,-9066,0,NzClock()+9.)','call SaveReal(udg_NzLedger,-9066,1,NzClock()+9.)').replace('        elseif LoadReal(udg_NzLedger,-9066,0)>NzClock() then','        elseif LoadReal(udg_NzLedger,-9066,1)>NzClock() and EntThreat(c,LoadUnitHandle(udg_NzLedger,-9065,1)) then\n            set foe=LoadUnitHandle(udg_NzLedger,-9065,1)\n        elseif LoadReal(udg_NzLedger,-9066,0)>NzClock() then')
p.write_text(s)
p=root.parent/'retinue_build.py'
s=p.read_text().replace(" if names&{'selfward'"," if 'sight' in names:return 0,24\n if names&{'selfward'")
p.write_text(s)

