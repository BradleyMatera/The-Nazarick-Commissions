from exp_build import *
import sys
tag=sys.argv[1]
script=(out/'war3map.j').read_text()
# Only listed moves count as a pass. Each set describes meaningful responses to the fixture.
expected={19:[1],20:[0],21:[0],22:[0,1,2,3],23:[0,1,2],24:[0],25:[0,1,3],26:[0],27:[3],28:[0],29:[0,1],30:[1,2],31:[2,3],32:[0],33:[1],34:[3],35:[2],36:[1],37:[0],38:[0],39:[0,1,2,3],40:[1,2],41:[1,3],42:[0,1,2,3],43:[0],44:[0]}
support={19,30,33,34,35,40,41}
srcfn=jf('EXLog','string key, string msg',r'''call PreloadGenClear()
call PreloadGenStart()
call Preload(msg)
call PreloadGenEnd("NazarickTests\\TAG_"+key+".txt")'''.replace('TAG',tag))
srcfn+='function EXExpect takes integer idx, integer id returns boolean\n'+'\n'.join(('if' if k==19 else 'elseif')+' idx=='+str(k)+' then\nreturn '+' or '.join("id=='"+spellid(k-1,j)+"'" for j in ids) for k,ids in expected.items())+'\nendif\nreturn false\nendfunction\n\n'
srcfn+=jf('EXSpy','unit c, unit u, integer id',r'''local integer idx=EntMember(c)
local integer current=LoadInteger(udg_NzLedger,-9760,0)
local integer phase=LoadInteger(udg_NzLedger,-9760,1)
local integer count=LoadInteger(udg_NzLedger,-9761,idx)
local unit injury=LoadUnitHandle(udg_NzLedger,-9760,3)
local unit foe=LoadUnitHandle(udg_NzLedger,-9760,4)
if idx<1 then
    return
endif
if idx==current then
    if phase<2 then
        call SaveInteger(udg_NzLedger,-9762,idx,1)
    elseif count==0 then
        call SaveInteger(udg_NzLedger,-9763,idx,id)
        call SaveBoolean(udg_NzLedger,-9764,idx,EXExpect(idx,id))
        call SaveBoolean(udg_NzLedger,-9765,idx,u==foe or u==injury or u==null)
    endif
endif
call SaveInteger(udg_NzLedger,-9761,idx,count+1)''')
srcfn+=jf('EXRun','nothing',(out/'qa_scenario.j').read_text().replace('IS_SUPPORT',' or '.join('idx=='+str(i) for i in sorted(support))))
script=replace(script,'function EntResolveSpell takes',srcfn.split('function EXRun')[0]+'function EntResolveSpell takes')
script=replace(script,'        call CompanyCast(c,u,id,x,y)','        call EXSpy(c,u,id)\n        call CompanyCast(c,u,id,x,y)')
script=replace(script,'function main takes','function EXRun'+srcfn.split('function EXRun')[1]+'function main takes')
script=replace(script,'    call RunInitializationTriggers(  )','    call RunInitializationTriggers(  )\n    call TimerStart(CreateTimer(),1.35,true,function EXRun)')
script=changefn(script,'MarchSpend','    if c==scout or MarchLinked(c) then','    if scout!=null and scout!=c and LoadReal(udg_NzLedger,k,-9581)>NzClock() then\n        call SaveBoolean(udg_NzLedger,-9770,1,true)\n    endif\n    if c==scout or MarchLinked(c) then')
script=changefn(script,'EntOrders','        call EntJoin(i,false)','        call SaveInteger(udg_NzLedger,-9783,i,id)\n        call EntJoin(i,false)')
script=changefn(script,'EntThink','    if not LoadBoolean','    call SaveStr(udg_NzLedger,-9782,i,"Skip life "+R2S(GetWidgetLife(c))+" | lock "+R2S(LoadReal(udg_NzLedger,-9061,i)-NzClock()))\n    if not LoadBoolean')
script=changefn(script,'EntThink','    if ok then','    call SaveStr(udg_NzLedger,-9782,i,"score "+I2S(best)+" slot "+I2S(bestSlot)+" ok "+I2S(IntegerTertiaryOp(ok,1,0))+" target "+I2S(GetUnitTypeId(winner))+" health "+R2S(worst)+" visible "+I2S(hostiles))\n    if ok then')
p=out/'qa.j';p.write_bytes(enc(script));compilej(p);m=root/f'NewWorldQA-{tag}.w3x';shutil.copyfile(arc,m);h=opened(m,False);assert add(h,str(p),b'war3map.j',0x80000200,2,2);assert cl(h)
