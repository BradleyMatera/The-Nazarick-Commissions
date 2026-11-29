from pathlib import Path
p=Path(__file__).resolve().parent/'systems.j';s=p.read_text()
s=s.replace(' or LoadInteger(udg_NzLedger,k,2)>=3 then',' then').replace('That officer or district is already committed, or the regional chain is complete.','That officer or district is already committed.')
s=s.replace('    call DCPrepare(r)\n    set c=null','''    if LoadInteger(udg_NzLedger,k,2)>=3 then
        if not HaveSavedReal(udg_NzLedger,k,30) then
            call SaveReal(udg_NzLedger,k,30,NzClock()+25.)
        endif
        call NzSay(NzName(i)+" is on standing duty in "+NzRegionName(r)+". Recall the officer whenever needed.")
    else
        call DCPrepare(r)
    endif
    set c=null''').replace('function DCVisit takes',(p.parent/'standing.j').read_text()+'\n\nfunction DCVisit takes')
s=s.replace('    if step==0 then','    if chapter>=3 then\n        call DCPosting(r,i)\n        return\n    endif\n    if step==0 then')
s=s.replace('        if chapter==2 then\n            call DCEnd','        if chapter==2 then\n            call NzSay(NzRegionName(r)+" now accepts standing relief or recruitment postings.")\n            call DCEnd')
p.write_text(s)
p=p.parent/'menu.j';s=p.read_text().replace('        elseif LoadInteger(udg_NzLedger,k,2)<3 then\n            call NzButton(d,"Appoint an officer",7040)','        elseif LoadInteger(udg_NzLedger,k,2)<3 then\n            call NzButton(d,"Appoint an officer",7040)\n        else\n            call NzButton(d,"Appoint a standing officer",7040)')
s=s.replace('        call DialogSetMessage(d,NzName(i)+" to "','        call DialogSetMessage(d,NzName(i)+" to "').replace('The officer continues through three chapters.','Cleared districts offer recurring standing duty.')
p.write_text(s)

