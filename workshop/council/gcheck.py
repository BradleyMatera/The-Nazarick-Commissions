from pathlib import Path
root=Path(__file__).resolve().parent
p=root/'extra_qa.j';s=p.read_text();s=s.replace('        call DCRally(5)','        call SaveUnitHandle(udg_NzLedger,-11702,3,LoadUnitHandle(udg_NzLedger,-11505,5))\n        call DCRally(5)')
s=s.replace('I2S(IntegerTertiaryOp(LoadUnitHandle(udg_NzLedger,-11505,5)!=null,1,0)))\n        call NzRecall','I2S(IntegerTertiaryOp(LoadUnitHandle(udg_NzLedger,-11505,5)!=null,1,0))+"; arrived as "+GetUnitName(LoadUnitHandle(udg_NzLedger,-11702,3)))\n        call NzRecall')
p.write_text(s)
p=root.parent/'charter_qa.py';s=p.read_text()
at="s=replace(s,'function main takes',fn+'function main takes')"
s=s.replace(at,"""s=changefn(s,'DCVisit','                call NzRecall(i,false)','''                call NzRecall(i,false)
                if IsUnitInRange(c,gg_unit_U000_0163,850.) and LoadBoolean(udg_NzLedger,-9060,i) then
                    call SaveInteger(udg_NzLedger,-11703,0,1+LoadInteger(udg_NzLedger,-11703,0))
                endif''')
"""+at)
s=s.replace('        call CMLog("done",','        call CMLog("arrivals",I2S(LoadInteger(udg_NzLedger,-11703,0))+" post-completion gate arrivals")\n        call CMLog("done",');p.write_text(s)

