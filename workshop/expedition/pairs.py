from pathlib import Path
r=Path(__file__).resolve().parent;p=r/'jobs.j';s=p.read_text()
s=s.replace('function MarchStart takes',(r/'tandem.j').read_text()+'\n\nfunction MarchStart takes')
s=s.replace('call SaveInteger(udg_NzLedger,k,4,1)','call SaveInteger(udg_NzLedger,k,4,1)\n    call SaveBoolean(udg_NzLedger,k,9,false)')
s=s.replace('    set u=null\n    set lead=null\n    set king=null','    call MarchTandem(s)\n    set u=null\n    set lead=null\n    set king=null',1)
s=s.replace('    set lead=MarchLead(s,king)','    call MarchTandem(s)\n    set lead=MarchLead(s,king)')
s=s.replace('    local real x=GetUnitX(post)','    local unit survivor=null\n    local unit camp=null\n    local integer n=0\n    local real x=GetUnitX(post)',1)
s=s.replace('        call SaveInteger(udg_NzLedger,50+r,31,IMinBJ(99,LoadInteger(udg_NzLedger,50+r,31)+8))','''        call SaveInteger(udg_NzLedger,50+r,31,IMinBJ(99,LoadInteger(udg_NzLedger,50+r,31)+8))
        set post=LoadUnitHandle(udg_NzLedger,-9604,3)
        set camp=LoadUnitHandle(udg_NzLedger,-9604,0)
        loop
            exitwhen n==2
            set survivor=CreateUnit(Player(PLAYER_NEUTRAL_PASSIVE),'nvil',GetUnitX(post)+70.*n,GetUnitY(post)+100.,270.)
            call BlzSetUnitName(survivor,"Returning forest villager")
            call IssuePointOrder(survivor,"move",GetUnitX(camp)+135.*n,GetUnitY(camp)-110.)
            set n=n+1
        endloop''')
p.write_text(s)
