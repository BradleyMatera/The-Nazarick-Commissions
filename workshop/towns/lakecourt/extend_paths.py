from pathlib import Path
base=Path(__file__).parent
def edit(file,changes):
 p=base/file;s=p.read_text(encoding='utf8')
 for a,b in changes:
  assert s.count(a)==1,(p,a);s=s.replace(a,b)
 p.write_text(s,encoding='utf8')
edit('footways.py', [("Only the six permanent public attendants use it.","The public attendants use it."),("for j in range(3):\n  node=", "for j in range(2 if r>=310 else 3):\n  node="),("        set j=j+1\n    endloop\nendfunction", """        if j<2 then
            call FootwayWalk(310,j)
            call FootwayWalk(311,j)
            call FootwayWalk(312,j)
            call FootwayWalk(313,j)
        endif
        set j=j+1
    endloop
endfunction""")])
edit('life.py',[("def satellite(path,k):","def satellite(path,k,anchors):"),("x,y=nearest(path,4,dx+ox,dy+oy);","x,y=anchors[j];"),("call DCOrderMove(u,LoadReal(udg_NzLedger,b,10+target),LoadReal(udg_NzLedger,b,14+target))","call FootwayWalk(310+k,j)"),(" (work/'footways.json')"," for k,(dx,dy,*_) in enumerate(sat):\n  graphs[310+k]=footways.model(path,4,[(dx+x,dy+y) for x,y in [(40,-95),(-115,92),(173,-62),(-60,-235)]])\n (work/'footways.json')"),("''.join(satellite(path,k) for k in range(4))+code+footways.runtime","''.join(satellite(path,k,graphs[310+k]['anchors'])+footways.seedcode(310+k,graphs[310+k]) for k in range(4))+footways.runtime+code"),('call ExecuteFunc("FootwaySeed5")\\n    call TimerStart','call ExecuteFunc("FootwaySeed5")\\n    call ExecuteFunc("FootwaySeed310")\\n    call ExecuteFunc("FootwaySeed311")\\n    call ExecuteFunc("FootwaySeed312")\\n    call ExecuteFunc("FootwaySeed313")\\n    call TimerStart')])
edit('trial.py',[("        if not localClan then\n","        if HaveSavedInteger(udg_NzLedger,nav,2000+j) then\n")])
edit('guidebook.py',[("tag='LakeCourtPatrol'","tag='LakeCourtLanding'")])
edit('cleanup.ps1',[("'LakeCourtPatrol'))","'LakeCourtPatrol','LakeCourtLanding'))")])

