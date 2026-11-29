from pathlib import Path
root=Path(__file__).resolve().parent
p=root/'systems.j';s=p.read_text();key='    return LoadStr(udg_NzLedger,-11200-r,10*'
s=s.replace(key,'''    if LoadInteger(udg_NzLedger,DCKey(r),2)>=3 then
        if LoadBoolean(udg_NzLedger,DCKey(r),3) then
            return "Standing recruitment"
        endif
        return "Standing relief"
    endif
'''+key,1);p.write_text(s)
p=root.parent/'charter_qa.py';s=p.read_text().replace('fn=fn[pos:]','fn=(out/"extra_qa.j").read_text()+"\\n"+fn[pos:]')
s=s.replace('        call PauseTimer(GetExpiredTimer())','        call TimerStart(CreateTimer(),1.,true,function CMExtras)\\n        call PauseTimer(GetExpiredTimer())'.replace('\\n','\n'))
s=s.replace('                set guards=guards+1\n            endif','''                set guards=guards+1
            else
                call CMLog("missing"+I2S(i),"Region "+I2S(r)+" range "+I2S(IntegerTertiaryOp(IsUnitInRange(king,LoadUnitHandle(udg_NzLedger,4,i),1200.),1,0))+" health "+R2S(GetWidgetLife(LoadUnitHandle(udg_NzLedger,4,i)))+" active "+I2S(LoadInteger(udg_NzLedger,-11000,i)))
            endif''')
p.write_text(s)

