from build import *
tag=sys.argv[1]
s=(C/'showcase.j').read_text(encoding='utf8');assert tag+'_boot' not in s or tag in s
code=jf('FigureArts','nothing',r'''local integer n=LoadInteger(udg_NzLedger,-13320,0)
local integer i
local integer slot
local unit c
local unit u
local integer raw
local integer id
local integer k
local string path
local string kind
local real x=17100.
local real y=-12300.
if n>=472 then
    call FigureLog("arts",I2S(LoadInteger(udg_NzLedger,-13320,1))+"/472 personal effect paths created by spell handlers")
    call PauseTimer(GetExpiredTimer())
    return
endif
call SaveInteger(udg_NzLedger,-13320,0,n+1)
if n<352 then
    set i=n/8
    set slot=ModuloInteger(n,8)
    set c=LoadUnitHandle(udg_NzLedger,4,i+1)
    set raw=NzUnitId(i+1)
    set id=LoadInteger(udg_NzLedger,raw,slot)
    set path=LoadStr(udg_NzLedger,-13202,i)+I2S(slot)+".mdx"
    set kind="court"
else
    set i=(n-352)/2+1
    set slot=ModuloInteger(n-352,2)
    set c=LoadUnitHandle(udg_NzLedger,-12000,i)
    set k=-12100-i
    set id=LoadInteger(udg_NzLedger,k,10+slot)
    set path=LoadStr(udg_NzLedger,-13202,43+i)+I2S(slot)+".mdx"
    set kind="city"
endif
if c!=null and GetWidgetLife(c)<=.405 and IsUnitType(c,UNIT_TYPE_HERO) then
    call ReviveHero(c,x,y,false)
endif
call ShowUnit(c,true)
call SetUnitX(c,x)
call SetUnitY(c,y)
set u=CreateUnit(Player(PLAYER_NEUTRAL_AGGRESSIVE),'hfoo',x+95.,y,180.)
call SetUnitPathing(u,false)
call BlzSetUnitMaxHP(u,200000)
call SetWidgetLife(u,155000.)
call SaveStr(udg_NzLedger,-13320,2,path)
call SaveBoolean(udg_NzLedger,-13320,3,false)
if n<352 then
    call CourtEquip(c,11*(slot/4))
    call SaveReal(udg_NzLedger,GetHandleId(c),id,0.)
    call CompanyCast(c,u,id,x+95.,y)
else
    call SaveReal(udg_NzLedger,k,20+slot,0.)
    if LoadInteger(udg_NzLedger,k,2+slot)>=6 then
        call SetUnitOwner(u,Player(5),false)
    endif
    call TownOrder(i,slot,u)
endif
if LoadBoolean(udg_NzLedger,-13320,3) then
    call SaveInteger(udg_NzLedger,-13320,1,1+LoadInteger(udg_NzLedger,-13320,1))
else
    call FigureLog("missing"+I2S(n),kind+" "+I2S(i)+" slot "+I2S(slot)+" id "+I2S(id)+" expected "+path+" caster "+I2S(GetUnitTypeId(c)))
endif
call RemoveSavedString(udg_NzLedger,-13320,2)
call RemoveUnit(u)
call ShowUnit(c,false)
set u=null
set c=null''')
s=s.replace('function FigureShow takes',code+'function FigureShow takes')
s=s.replace('call FigureLog("done","108 models, 27 groups")','call FigureLog("done","108 models, 27 groups")\n        call TimerStart(CreateTimer(),.16,true,function FigureArts)')
key='    local effect e=AddSpecialEffect(path,x,y)';start=s.index('function NzFx takes');end=s.index('endfunction',start);fn=s[start:end];assert key in fn
fn=fn.replace(key,key+'\n    if e!=null and HaveSavedString(udg_NzLedger,-13320,2) and LoadStr(udg_NzLedger,-13320,2)==path then\n        call SaveBoolean(udg_NzLedger,-13320,3,true)\n    endif')
s=s[:start]+fn+s[end:]
p=C/'fxcheck.j';p.write_bytes(enc(s));compilej(p);qa=root/('NewWorldQA-'+tag+'.w3x');h=opened(qa,False);assert add(h,str(p),b'war3map.j',0x80000200,2,2);assert cl(h)

