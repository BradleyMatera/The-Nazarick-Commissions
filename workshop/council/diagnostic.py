from pathlib import Path
b=Path(__file__).resolve().parent.parent
p=b/'charter_qa.py';s=p.read_text().replace('if t==4 then','''call CMLog("start"+I2S(r),"commission "+I2S(LoadInteger(udg_NzLedger,DCKey(r),1))+" | leader HP "+R2S(GetWidgetLife(LoadUnitHandle(udg_NzLedger,4,LoadInteger(udg_NzLedger,-11701,r)))))
    if t==4 then''').replace('I2S(n)+"/"+I2S(LoadInteger(udg_NzLedger,k,4))','I2S(n)+"@"+I2S(LoadInteger(udg_NzLedger,k,1))+"/"+I2S(LoadInteger(udg_NzLedger,k,4))')
idx=s.index("s=replace(s,'function main takes'")
s=s[:idx]+"""pos=fn.index('function CMRun')
s=replace(s,'function DCKey takes',fn[:pos]+'function DCKey takes')
fn=fn[pos:]
s=changefn(s,'DCEnd','    call DCClear(r)','''    call CMLog("end"+I2S(r),"chapter "+I2S(LoadInteger(udg_NzLedger,k,2))+" | step "+I2S(LoadInteger(udg_NzLedger,k,4))+" | leader "+R2S(GetWidgetLife(c))+" | subject "+R2S(GetWidgetLife(LoadUnitHandle(udg_NzLedger,k,50)))+" | at "+R2S(GetUnitX(c))+","+R2S(GetUnitY(c))+" | goal "+R2S(GetUnitX(LoadUnitHandle(udg_NzLedger,k,51)))+","+R2S(GetUnitY(LoadUnitHandle(udg_NzLedger,k,51))))
    call DCClear(r)''')
"""+s[idx:]
# Exercise the no-dialog path for the majority of dispatches.
s=s.replace('    call DCSend(r,LoadInteger(udg_NzLedger,-11701,r),r==8 or r==13)','''    if r==8 or r==13 then
        call DCRemoteOrder("-send "+I2S(LoadInteger(udg_NzLedger,-11701,r))+" "+I2S(r+1)+" levy")
    else
        call DCRemoteOrder("-send "+I2S(LoadInteger(udg_NzLedger,-11701,r))+" "+I2S(r+1)+" aid")
    endif''')
p.write_text(s)
