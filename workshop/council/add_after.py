from pathlib import Path
o=Path(__file__).resolve().parent
p=o/'menu.j';s=p.read_text().replace('function DCWarrant takes',(o/'aftermath.j').read_text()+'\n\nfunction DCWarrant takes').replace('    call SaveStr(udg_NzLedger,k,15,result)','    call DCCouncilScene(era,military,r,neighbor)\n    call SaveStr(udg_NzLedger,k,15,result)')
s=s.replace('            call EnvReport(r)','''            call EnvReport(r)
            set j=0
            loop
                exitwhen j>=LoadInteger(udg_NzLedger,DCKey(r),2)
                call NzSay(LoadStr(udg_NzLedger,DCKey(r),20+j))
                set j=j+1
            endloop''')
p.write_text(s)
p=o/'systems.j';s=p.read_text().replace('    call SaveStr(udg_NzLedger,k,15,news)','    call SaveStr(udg_NzLedger,k,20+LoadInteger(udg_NzLedger,k,2),news)\n    call SaveStr(udg_NzLedger,k,15,news)')
p.write_text(s)
p=o.parent/'charter_build.py';s=p.read_text().replace('    call DCSeed()\n    call TimerStart','    call DCSeed()\n    call TimerStart(CreateTimer(),12.,true,function DCAftermath)\n    call TimerStart')
p.write_text(s)
