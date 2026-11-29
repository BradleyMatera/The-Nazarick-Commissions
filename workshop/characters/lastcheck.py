from build import *
tag='figuresStreet'
s=(C/'street.j').read_text(encoding='utf8')
# Install the same spell instrumentation as the first visual test, with personal ability IDs from the matching active folio.
fx=(C/'fxcheck.j').read_text(encoding='utf8')
def fn(text,name):
 a=text.index('function '+name+' takes');return text[a:text.index('endfunction',a)+len('endfunction')]
s=s.replace(fn(s,'NzFx'),fn(fx,'NzFx'))
spell=fn(fx,'FigureArts').replace('set c=LoadUnitHandle(udg_NzLedger,4,i+1)','''set c=LoadUnitHandle(udg_NzLedger,4,i+1)
        if c==null then
            call NzRecall(i+1,true)
            set c=LoadUnitHandle(udg_NzLedger,4,i+1)
        endif''').replace('call CourtEquip(c,11*(slot/4))','call CourtEquip(c,11*(slot/4))\n        set id=LoadInteger(udg_NzLedger,raw,44*(slot/4)+ModuloInteger(slot,4))')
workers=json.loads((C/'workers.json').read_text());zs=json.loads((D/'zones.json').read_text())
seed='\n'.join('call SaveInteger(udg_NzLedger,-13350,'+str(r)+','+str(next(n for n,z in enumerate(zs) if z[0]==r))+')' for r in range(15))
check='\n'.join("if BlzGetUnitSkin(LoadUnitHandle(udg_NzLedger,"+str(-12200-n)+",60))=='wC%02d' then\nset found=found+1\nendif"%z[0] for n,z in enumerate(zs))
work=jf('FigureWorkers','nothing',r'''local integer t=LoadInteger(udg_NzLedger,-13351,0)
local integer pg=t/10
local integer tick=ModuloInteger(t,10)
local integer found=0
local integer j=0
local integer idx
local real cx=17300.
local real y=-12200.
local unit u
if t==0 then
    SEED
    CHECK
    call FigureLog("workers",I2S(found)+"/56 street workers wear their district model")
endif
call SaveInteger(udg_NzLedger,-13351,0,t+1)
if pg>=4 then
    call FigureLog("workersDone","15 occupational models, 4 groups")
    call TimerStart(CreateTimer(),.16,true,function FigureArts)
    call PauseTimer(GetExpiredTimer())
    return
endif
call FogEnable(false)
call FogMaskEnable(false)
call SetCameraField(CAMERA_FIELD_ANGLE_OF_ATTACK,337.,0.)
call SetCameraField(CAMERA_FIELD_TARGET_DISTANCE,660.,0.)
call SetCameraField(CAMERA_FIELD_ZOFFSET,45.,0.)
call SetCameraPosition(cx,y)
loop
    exitwhen j==4
    set idx=pg*4+j
    if idx<15 then
        set u=LoadUnitHandle(udg_NzLedger,-12200-LoadInteger(udg_NzLedger,-13350,idx),60)
        call SetUnitX(u,cx+(j-1.5)*125.)
        call SetUnitY(u,y)
        call BlzSetUnitFacingEx(u,270.)
        if tick==0 then
            call IssueImmediateOrder(u,"stop")
            call SetUnitMoveSpeed(u,0.)
            call SetUnitAnimationByIndex(u,0)
        elseif tick==5 then
            call SetUnitAnimationByIndex(u,16)
        endif
    endif
    set j=j+1
endloop
if tick==2 then
    call FigureLog("frame",I2S(28+pg)+"_stand")
elseif tick==6 then
    call FigureLog("frame",I2S(28+pg)+"_cast")
elseif tick==9 then
    set j=0
    loop
        exitwhen j>=4 or pg*4+j>=15
        call ShowUnit(LoadUnitHandle(udg_NzLedger,-12200-LoadInteger(udg_NzLedger,-13350,pg*4+j),60),false)
        set j=j+1
    endloop
endif
set u=null'''.replace('SEED',seed).replace('CHECK',check))
s=s.replace('function FigureStreet takes',spell+'\n'+work+'\nfunction FigureStreet takes').replace('call FigureLog("done","Corrected eight legacy costume tints and checked E-Rantel")','call TimerStart(CreateTimer(),.42,true,function FigureWorkers)').replace('call FigureLog("arts",','call FigureLog("done","Visual, civilian and art tests complete")\n        call FigureLog("arts",')
# Move the final city actors away from the test platform before showing the workers.
s=s.replace('if t==0 then\n        '+seed.splitlines()[0],'if t==0 then\n        call ShowUnit(LoadUnitHandle(udg_NzLedger,-13203,0),false)\n        call ShowUnit(LoadUnitHandle(udg_NzLedger,-13203,1),false)\n        call ShowUnit(LoadUnitHandle(udg_NzLedger,-13203,2),false)\n        call ShowUnit(LoadUnitHandle(udg_NzLedger,-13203,3),false)\n        '+seed.splitlines()[0])
p=C/'lastcheck.j';p.write_bytes(enc(s));compilej(p);qa=root/('NewWorldQA-'+tag+'.w3x');h=opened(qa,False);assert add(h,str(p),b'war3map.j',0x80000200,2,2);assert cl(h)

