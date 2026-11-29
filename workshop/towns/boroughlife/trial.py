from laws import *
tag=sys.argv[1]
def mk():
 layout=json.loads((work/'layout.json').read_text());j=(out/'war3map.j').read_text(encoding='utf8')
 j=j.replace('globals\n','globals\ninteger QTick=0\ninteger QPass=0\ninteger QBad=0\ninteger QArt=0\ninteger QArtBad=0\ninteger QDone=0\nunit array QWalker\n',1)
 # Quieten repeated charters during the stress test, without changing any orders or dispatch results.
 j=j.replace('    call DisplayTimedTextToPlayer(Player(5),0,0,9,s)','    if QTick>0 then\n        return\n    endif\n    call DisplayTimedTextToPlayer(Player(5),0,0,9,s)',1)
 k=j.index('function BLScenery0 takes');end=j.index('function WorldSurveyBlock0 takes',k)
 def proof(m):
  raw,x,y=m.group(1,2,3);return m[0]+f"\nset QArt=QArt+1\nif GetUnitTypeId(u)!='{raw}' or RAbsBJ(GetUnitX(u)-({x}))>2. or RAbsBJ(GetUnitY(u)-({y}))>2. then\nset QArtBad=QArtBad+1\nendif"
 sec,count=re.subn(r"set u=CreateUnit\(Player\(PLAYER_NEUTRAL_PASSIVE\),'([^']+)',([-\d.]+),([-\d.]+),[^\n]+\ncall SetUnitX[^\n]+\ncall SetUnitY[^\n]+\ncall BlzSetUnitFacingEx[^\n]+\ncall SetUnitScale[^\n]+",proof,j[k:end]);assert count==350;j=j[:k]+sec+j[end:]
 q=r'''function QLog takes string key,string value returns nothing
call PreloadGenClear()
call PreloadGenStart()
call Preload(value)
call PreloadGenEnd("NazarickTests\\TAG_"+key+".txt")
endfunction
function QVisits takes integer n,integer ix returns nothing
local integer b=-25200-n
local integer who=ModuloInteger(ix,44)+1
local boolean levy=ix>=44
local integer st=LoadInteger(udg_NzLedger,b,200+who)
local integer role=0
local boolean ok
local unit envoy
local string cmd="aid"
if levy then
 set st=4
 set cmd="levy"
endif
call AtlasChat("-envoy "+I2S(who)+" "+I2S(n)+" "+cmd)
set envoy=LoadUnitHandle(udg_NzLedger,4,who)
set ok=envoy!=null and GetUnitTypeId(envoy)==NzUnitId(who) and IsUnitInRangeXY(envoy,LoadReal(udg_NzLedger,b,107),LoadReal(udg_NzLedger,b,117),220.) and LoadInteger(udg_NzLedger,b,28)==who and LoadInteger(udg_NzLedger,b,30)==who and LoadInteger(udg_NzLedger,b,31)==st and LoadInteger(udg_NzLedger,-11000,who)==n+100
loop
 exitwhen role>2
 set ok=ok and LoadInteger(udg_NzLedger,b,84+role)==BLStop(role,BLPhase(),st) and GetUnitTypeId(LoadUnitHandle(udg_NzLedger,b,80+role))=='bCiv'
 set role=role+1
endloop
call DCRemoteOrder("-recall "+I2S(who))
set ok=ok and LoadInteger(udg_NzLedger,-11000,who)==0 and LoadInteger(udg_NzLedger,b,28)==0 and LoadInteger(udg_NzLedger,b,31)==0 and IsUnitInRange(envoy,gg_unit_U000_0163,850.)
if ok then
 set QPass=QPass+1
else
 set QBad=QBad+1
 if QBad<=15 then
  call QLog("error"+I2S(QBad),I2S(n)+"|"+I2S(who)+"|"+I2S(ix)+"|"+I2S(st)+"|"+I2S(GetUnitTypeId(envoy))+"|"+I2S(NzUnitId(who)))
 endif
endif
set envoy=null
endfunction
function QSample takes integer n,integer phase returns nothing
local integer b=-25200-n
local integer role=0
local integer stop
local unit u
local real dx
local real dy
local string s=""
loop
 exitwhen role>2
 set u=LoadUnitHandle(udg_NzLedger,b,80+role)
 set stop=LoadInteger(udg_NzLedger,b,84+role)
 set dx=GetUnitX(u)-(LoadReal(udg_NzLedger,b,100+stop)+I2R(role-1)*18.)
 set dy=GetUnitY(u)-LoadReal(udg_NzLedger,b,110+stop)
 set s=s+I2S(stop)+","+I2S(R2I(SquareRoot(dx*dx+dy*dy)))+","+I2S(BlzGetUnitSkin(u))+";"
 set role=role+1
endloop
set u=QWalker[n]
set dx=GetUnitX(u)-LoadReal(udg_NzLedger,b,101)
set dy=GetUnitY(u)-LoadReal(udg_NzLedger,b,111)
call QLog("shift"+I2S(phase)+"_"+I2S(n),s+I2S(R2I(SquareRoot(dx*dx+dy*dy))))
set u=null
endfunction
function QPhotos takes integer n returns nothing
local integer b=-25200-n
call SetCameraField(CAMERA_FIELD_ROTATION,90.,0.)
call SetCameraField(CAMERA_FIELD_ANGLE_OF_ATTACK,312.,0.)
call SetCameraField(CAMERA_FIELD_TARGET_DISTANCE,1920.,0.)
call SetCameraPosition(LoadReal(udg_NzLedger,b,102),LoadReal(udg_NzLedger,b,112)-115.)
endfunction
function QTour takes nothing returns nothing
local integer t=QTick
local integer phase
local integer u
local integer n
local integer i=0
local integer b
local integer pass
local unit walker
local unit king=gg_unit_U000_0163
set QTick=QTick+1
if t<280 then
 set phase=t/70
 set u=ModuloInteger(t,70)
 if u==0 then
  if phase==0 then
   call SetFloatGameState(GAME_STATE_TIME_OF_DAY,6.)
  elseif phase==1 then
   call SetFloatGameState(GAME_STATE_TIME_OF_DAY,12.)
  elseif phase==2 then
   call SetFloatGameState(GAME_STATE_TIME_OF_DAY,18.)
  else
   call SetFloatGameState(GAME_STATE_TIME_OF_DAY,23.)
  endif
 endif
 if t<10 then
  set n=t*5+1
  loop
   exitwhen i>=5
   set b=-25200-n
   set walker=CreateUnit(Player(PLAYER_NEUTRAL_PASSIVE),'bCiv',LoadReal(udg_NzLedger,b,107),LoadReal(udg_NzLedger,b,117),90.)
   set QWalker[n]=walker
   call IssuePointOrder(walker,"move",LoadReal(udg_NzLedger,b,101),LoadReal(udg_NzLedger,b,111))
   set n=n+1
   set i=i+1
  endloop
 endif
 if u>=54 and u<64 then
  set n=(u-54)*5+1
  loop
   exitwhen i==5
   call QSample(n+i,phase)
   set i=i+1
  endloop
 endif
elseif t<1380 then
 set phase=t-280
 set n=phase/22+1
 set u=ModuloInteger(phase,22)
 if phase==0 then
  call SetFloatGameState(GAME_STATE_TIME_OF_DAY,12.)
 endif
 if u==0 then
  call RemoveUnit(QWalker[n])
  call QPhotos(n)
 endif
 loop
  exitwhen i>=4
  call QVisits(n,u*4+i)
  set i=i+1
 endloop
 if u==12 then
  call ClearTextMessages()
  call QLog("frame",I2S(n)+"_stand")
 elseif u==21 then
  call QLog("town"+I2S(n),I2S(QPass)+"|"+I2S(QBad))
 endif
elseif t==1380 then
 call DCRemoteOrder("-send 4 7 aid")
 call QLog("circuit",I2S(LoadInteger(udg_NzLedger,-25208,30))+"|"+I2S(LoadInteger(udg_NzLedger,-25229,30)))
 call AtlasChat("-envoy 2 8 levy")
 call AtlasChat("-envoy 2 9 aid")
 call AtlasChat("-envoy 3 8 aid")
 call AtlasChat("-envoy 3 9 aid")
 call QLog("parallel",I2S(LoadInteger(udg_NzLedger,-25208,28))+"|"+I2S(LoadInteger(udg_NzLedger,-25209,28))+"|"+I2S(LoadInteger(udg_NzLedger,-25208,35))+"|"+I2S(LoadInteger(udg_NzLedger,-25209,35)))
 call DCRemoteOrder("-recall 4")
 call DCRemoteOrder("-recall 3")
elseif t==1645 then
 call QLog("levy",I2S(LoadInteger(udg_NzLedger,-25208,38))+"|"+I2S(LoadInteger(udg_NzLedger,-25208,35))+"|"+I2S(LoadInteger(udg_NzLedger,-25208,34))+"|"+I2S(LoadInteger(udg_NzLedger,-25209,31)))
 call DCRemoteOrder("-recall 2")
 call AtlasChat("-envoy 7 8 aid")
elseif t==1910 then
 call QLog("aid",I2S(LoadInteger(udg_NzLedger,-25208,38))+"|"+I2S(LoadInteger(udg_NzLedger,-25208,35))+"|"+I2S(LoadInteger(udg_NzLedger,-25208,34))+"|"+I2S(LoadInteger(udg_NzLedger,-25209,31)))
 call DCRemoteOrder("-recall 7")
 call QLog("done",I2S(QArt)+"|"+I2S(QArtBad)+"|"+I2S(QPass)+"|"+I2S(QBad)+"|"+R2S(GetUnitX(king)-LoadReal(udg_NzLedger,-25009,1))+"|"+R2S(GetUnitY(king)-LoadReal(udg_NzLedger,-25009,2)))
 call PauseTimer(GetExpiredTimer())
endif
set walker=null
set king=null
endfunction
function QStart takes nothing returns nothing
call SaveReal(udg_NzLedger,-25009,1,GetUnitX(gg_unit_U000_0163))
call SaveReal(udg_NzLedger,-25009,2,GetUnitY(gg_unit_U000_0163))
call FogEnable(false)
call FogMaskEnable(false)
call SuspendTimeOfDay(true)
call SetGameSpeed(MAP_SPEED_FASTEST)
call SetTerrainFogEx(0,9000.,16000.,0.,.55,.63,.61)
call QLog("boot","Ward register")
call TimerStart(CreateTimer(),.19,true,function QTour)
endfunction
'''.replace('TAG',tag)
 j=j.replace('function main takes',q+'function main takes').replace('    call RunInitializationTriggers(  )','    call RunInitializationTriggers(  )\n    call TimerStart(CreateTimer(),7.,false,function QStart)')
 path=work/(tag+'.j');path.write_bytes(enc(j));compilej(path)
 qa=root/f'NewWorldQA-{tag}.w3x';shutil.copyfile(candidate,qa);h=opened(qa,False)
 try:assert add(h,str(path),b'war3map.j',0x80000200,2,2)
 finally:cl(h)
if __name__=='__main__':mk()

