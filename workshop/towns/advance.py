from pathlib import Path
p=Path(__file__).parent
f=p/'build.py';s=f.read_text();s=s.replace('from episodes import','from acts import acts,cast\nfrom episodes import')
key=' localzone=[0,0,1,1,0,1,3,2,1,0,0,0]'
assert key in s
s=s.replace(" old=base('war3map.j').decode();legacy=",'''  write(lines,'Integer',b,19,r)
  rawcast,who=cast[ep];write(lines,'Integer',b,22,"'"+rawcast+"'");write(lines,'Str',b,23,who)
  if ep in acts:
   raw1,name1,raw2,name2,msg=acts[ep]
   write(lines,'Integer',b,14,"'"+raw1+"'");write(lines,'Str',b,15,name1);write(lines,'Integer',b,16,"'"+raw2+"'" if raw2 else 0);write(lines,'Str',b,17,name2);write(lines,'Str',b,18,msg)
 old=base('war3map.j').decode();legacy=''')
s=s.replace("systems=systems.replace('function SagaPulse takes'","systems=systems.replace('function SagaPulse takes',(D/'stages.j').read_text()+'\\\\nfunction SagaPulse takes')\n systems=systems.replace('function SagaPulse takes'")
f.write_text(s)
f=p/'chronicle.j';s=f.read_text().replace('exitwhen j>=9','exitwhen j>=10')
s=s.replace('    if mode==0 then','''    set u=SagaLive(9,Player(5),LoadInteger(udg_NzLedger,b,22),x-190.,y+85.,LoadStr(udg_NzLedger,b,23),16000)
    call IssueTargetOrder(u,"move",guest)
    if mode==0 then''').replace('    if LoadInteger(udg_NzLedger,-12500-ep,1)==0 then','''    if alive==0 and SagaSecondAct(ep) then
        return
    endif
    if LoadInteger(udg_NzLedger,-12500-ep,1)==0 then''').replace('    if military then','    call SaveReal(udg_NzLedger,-12403,ep+20,NzClock())\n    if military then')
f.write_text(s)
f=p/'controls.j';s=f.read_text().replace('LoadStr(udg_NzLedger,b,9))','LoadStr(udg_NzLedger,b,9)+SagaWitness(LoadInteger(udg_NzLedger,b,0)))').replace('        call NzSay(LoadStr(udg_NzLedger,-12500-ep,8))','''        if LoadBoolean(udg_NzLedger,-12401,43) then
            call NzSay(LoadStr(udg_NzLedger,-12500-ep,18))
        endif
        call NzSay(LoadStr(udg_NzLedger,-12500-ep,8))''');f.write_text(s)
f=p/'episodes.py';s=f.read_text().replace("'hfoo','nban','ubdr','Udre','uske','nmrm'","'hfoo','nban','nzB9','E003','uske','nzB5'").replace('"Lizardman challenge party"','"Zaryusu Shasha"').replace('"Giant of the East"','"Tob warband scout"').replace('"Foresight incursion"','"Worker expedition vanguard"').replace('"Jircniv', '"Jircniv');f.write_text(s)

