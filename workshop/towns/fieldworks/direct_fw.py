from base_fw import *
def edit(file,pairs):
 p=base/file;s=p.read_text(encoding='utf8')
 for a,b in pairs:assert s.count(a)==1,(file,a);s=s.replace(a,b)
 p.write_text(s,encoding='utf8')
edit('signals_fw.py',[("'PivotPoints 4 { {0,0,0}, '+(f'{{{x},{y},{z0}}}, '*3)+'}'","'CollisionShape \"Worktable\" { ObjectId 4, Box, Vertices 2 { {-51,-38,0}, {53,30,111}, } } PivotPoints 5 { {0,0,0}, '+(f'{{{x},{y},{z0}}}, '*3)+'{0,0,0}, }'"),('decoded.Sequences.length!==4 || decoded.Bones.length!==4 ||','decoded.Sequences.length!==4 || decoded.Bones.length!==4 || decoded.CollisionShapes.length!==1 ||')])
edit('world_fw.py',[("patchrow(row,'unam',3,labels[k]);","patchrow(row,'uabi',3,'Avul');patchrow(row,'ussc',1,1.35);patchrow(row,'unam',3,labels[k]);"),("f'call SaveUnitHandle(udg_NzLedger,{key},75,u)'","f'call SaveInteger(udg_NzLedger,GetHandleId(u),-24501,{k+1})',f'call SaveUnitHandle(udg_NzLedger,{key},75,u)'"),(" change('    if s==\"-leavewatch\" then'",''' change('function WorldAudience takes nothing returns nothing\\n    local unit u=GetTriggerUnit()\\n    if',"""function WorldAudience takes nothing returns nothing
    local unit u=GetTriggerUnit()
    local integer work=LoadInteger(udg_NzLedger,GetHandleId(u),-24501)
    if work>=1 and work<=6 then
        call SaveInteger(udg_NzLedger,-11001,3,IntegerTertiaryOp(work<=3,2,8))
        call DCBoard(7141+ModuloInteger(work-1,3))
    elseif""")
 change('    if s=="-leavewatch" then' '''.rstrip()),('On the dispatch board open District streets and services, then Local relief work.','Select a work post, or open Local relief work on the dispatch board.')])

