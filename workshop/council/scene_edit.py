from pathlib import Path
p=Path(__file__).resolve().parent/'systems.j';s=p.read_text()
s=s.replace('function DCPrepare takes',(p.parent/'setpieces.j').read_text()+'\n\nfunction DCPrepare takes')
s=s.replace('    if (kind==2 or kind==6) and LoadInteger','    call DCScene(r,chapter,kind,c)\n    if (kind==2 or kind==6) and LoadInteger')
s=s.replace('''        if GetWidgetLife(actor)<=.405 then
            set done=true
        else''','''        if GetWidgetLife(actor)<=.405 then
            set actor=LoadUnitHandle(udg_NzLedger,k,54)
        endif
        if GetWidgetLife(actor)<=.405 then
            set done=true
        else''')
s=s.replace('call NzSay(NzRegionName(r)+" reports its officer lost. The unfinished chapter can be reassigned.")','''call SaveStr(udg_NzLedger,k,15,NzName(i)+" was lost during "+DCLabel(r,1)+". The district requests a replacement.")
        call NzSay(NzRegionName(r)+" | "+LoadStr(udg_NzLedger,k,15))''')
s=s.replace('call NzSay(NzName(i)+" broke off "+DCLabel(r,1)+". The court will accept a fresh commission.")','''if actor!=null and GetWidgetLife(actor)<=.405 and (kind==1 or kind==2 or kind==6) then
            call SaveStr(udg_NzLedger,k,15,NzName(i)+" lost a protected local during "+DCLabel(r,1)+".")
            call EnvCredit(r,-4,LoadStr(udg_NzLedger,k,15))
            call NzOpinion(r,4)
        else
            call SaveStr(udg_NzLedger,k,15,NzName(i)+" returned without completing "+DCLabel(r,1)+".")
        endif
        call NzSay(LoadStr(udg_NzLedger,k,15)+" The court will accept a fresh commission.")''')
p.write_text(s)
