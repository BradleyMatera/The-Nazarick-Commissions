from common import *
tag='chronRoster'
s=(stage/'war3map.j').read_text(encoding='utf8')
def grab(file,name):
 text=(root/file).read_text(encoding='utf8')
 return re.search(r'(?ms)^function '+name+r' takes .*?^endfunction',text)[0]+'\n\n'
def tagged(text):
 return re.sub(r'(NazarickTests\\\\)[A-Za-z]+_',lambda m:m[1]+tag+'_',text)
early=tagged(grab('retinue/qa.j','ESLog')+grab('retinue/qa.j','ESRun'))
# Reuse the independent, single-officer scenarios directly.
start=early.index('    if tick>=6')
end=early.index('    elseif tick>=33 then',start)
early=early[:start]+'''    if tick==1 then
        call DepthTravel(2)
        call EntCompany(false)
        call ESLog("boot","Starting 44 single-officer encounters")
    endif
    if tick>=2 then
'''+early[end+len('    elseif tick>=33 then\n'):]
early=early.replace('tick-33','tick-2').replace('call PauseTimer(GetExpiredTimer())','call PauseTimer(GetExpiredTimer())\n            call TimerStart(CreateTimer(),1.35,true,function EXRun)')
late=tagged(grab('expedition/qa.j','EXRun'))
late=late[:late.index('    elseif tick==164 then')]+'''    elseif tick==164 then
        call RosterLog("handoff","Combat pair finished; starting 44 deployments")
        call PauseTimer(GetExpiredTimer())
        call TimerStart(CreateTimer(),1.,true,function RosterRun)
    endif
endfunction
'''
roster=tagged(grab('council/rosterqa.j','RosterLog')+grab('council/rosterqa.j','RosterRun')).replace('RosterLog("boot"','RosterLog("fieldboot"')
spy=tagged(''.join(grab('expedition/qa.j',name) for name in ('EXLog','EXExpect','EXSpy'))).replace('if idx<1 then','if idx<1 or (idx!=current and current==0) then')
spy=spy.replace('if idx==current then','if idx==current then')
s=s.replace('function EntResolveSpell takes',spy+'function EntResolveSpell takes',1)
team='    if c==scout or MarchLinked(c) then'
assert s.count(team)==1
s=s.replace(team,'    if scout!=null and scout!=c and LoadReal(udg_NzLedger,k,-9581)>NzClock() then\n        call SaveBoolean(udg_NzLedger,-9770,1,true)\n    endif\n'+team)
anchor='        call CompanyCast(c,u,id,x,y)'
assert s.count(anchor)==1
s=s.replace(anchor,'        call EXSpy(c,u,id)\n        call SaveInteger(udg_NzLedger,-9403,EntMember(c),1+LoadInteger(udg_NzLedger,-9403,EntMember(c)))\n'+anchor)
s=s.replace('function main takes',roster+late+early+'function main takes').replace('    call RunInitializationTriggers(  )','    call RunInitializationTriggers(  )\n    call TimerStart(CreateTimer(),1.65,true,function ESRun)')
p=D/'rosterproof.j';p.write_bytes(enc(s));compilej(p)
target=root/('NewWorldQA-'+tag+'.w3x');shutil.copyfile(D/'install.tmp',target);h=opened(target,False);assert add(h,str(p),b'war3map.j',0x80000200,2,2);assert cl(h)

