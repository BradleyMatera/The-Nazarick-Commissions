from build import *
tag='figuresStreet'
s=(C/'showcase.j').read_text(encoding='utf8');assert tag+'_' in s
script=jf('FigureStreet','nothing',r'''local integer t=LoadInteger(udg_NzLedger,-13348,0)
local unit liz=LoadUnitHandle(udg_NzLedger,-12000,3)
local unit hero=gg_unit_U000_0163
local unit u
local real x=GetUnitX(liz)
local real y=GetUnitY(liz)
call SaveInteger(udg_NzLedger,-13348,0,t+1)
if t==0 then
    call NzGate(hero,x+95.,y-110.,false)
    call NzRecall(1,false)
    call NzRecall(11,false)
    call SetUnitPosition(LoadUnitHandle(udg_NzLedger,4,1),x-125.,y-45.)
    call SetUnitPosition(LoadUnitHandle(udg_NzLedger,4,11),x+34.,y-85.)
    call SetCameraField(CAMERA_FIELD_ANGLE_OF_ATTACK,321.,0.)
    call SetCameraField(CAMERA_FIELD_TARGET_DISTANCE,980.,0.)
    call SetCameraField(CAMERA_FIELD_ZOFFSET,18.,0.)
    call SetCameraPosition(x,y)
    call ClearTextMessages()
elseif t==2 then
    set u=CreateUnit(Player(5),'hfoo',x+54.,y-28.,225.)
    call SetWidgetLife(u,18.)
    call SaveUnitHandle(udg_NzLedger,-13348,1,u)
    call SaveReal(udg_NzLedger,-12103,20,0.)
    call TownThink(3,false,0)
    call FigureLog("frame","27_cast")
elseif t==7 then
    call FigureLog("street","Lizie patient from 18 to "+R2S(GetWidgetLife(LoadUnitHandle(udg_NzLedger,-13348,1))))
    call FigureLog("done","Corrected eight legacy costume tints and checked E-Rantel")
    call PauseTimer(GetExpiredTimer())
endif
set liz=null
set hero=null
set u=null''')
s=s.replace('function FigureShow takes',script+'function FigureShow takes');s=s.replace('local integer pg=t/20','local integer pg=13+t/20').replace('if pg>=27 then','if pg>=16 then').replace('call FigureLog("done","108 models, 27 groups")','call TimerStart(CreateTimer(),.6,true,function FigureStreet)')
p=C/'street.j';p.write_bytes(enc(s));compilej(p);f=root/('NewWorldQA-'+tag+'.w3x');h=opened(f,False);assert add(h,str(p),b'war3map.j',0x80000200,2,2);assert cl(h)

