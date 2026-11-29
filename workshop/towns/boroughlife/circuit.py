from realm import *
tag='WardCircuitB'
s=(work/'trial.py').read_text(encoding='utf8')
s=s.replace('tag=sys.argv[1]',"tag='WardCircuitB'")
s=s.replace(" k=j.index('function BLScenery0",''' j=j.replace('call SetUnitAnimationByIndex(LoadUnitHandle(udg_NzLedger,b,75),st)','call SetUnitAnimationByIndex(LoadUnitHandle(udg_NzLedger,b,75),st)\\n        call SaveInteger(udg_NzLedger,b,76,st+1)')
 k=j.index('function BLScenery0''')
s=s.replace('set ok=envoy!=null','set ok=GetUnitTypeId(LoadUnitHandle(udg_NzLedger,b,75))!=0 and LoadInteger(udg_NzLedger,b,76)==st+1 and envoy!=null')
# Use a smaller sampling window during dispatch. Retain the full day cycle and the attended economics timers.
s=s.replace('t<1380','t<580').replace('phase/22+1','phase/6+1').replace('ModuloInteger(phase,22)','ModuloInteger(phase,6)').replace('exitwhen i>=4','exitwhen i>=15 or u*15+i>=88').replace('QVisits(n,u*4+i)','QVisits(n,u*15+i)').replace('if u==12 then','if u==2 then').replace('elseif u==21 then','elseif u==5 then').replace('t==1380','t==580').replace('t==1645','t==845').replace('t==1910','t==1110')
a=' call QLog("done",I2S(QArt)'
s=s.replace(a,''' call QLog("base",I2S(QArt)''')
a=' call PauseTimer(GetExpiredTimer())'
s=s.replace(a,r''' call SetUnitPosition(king,LoadReal(udg_NzLedger,-25228,107),LoadReal(udg_NzLedger,-25228,117))
 call AtlasChat("-ferry")
 call QLog("outbound",I2S(IntegerTertiaryOp(IsUnitInRangeXY(king,LoadReal(udg_NzLedger,-25226,107),LoadReal(udg_NzLedger,-25226,117),150.),1,0)))
 call AtlasChat("-ferry")
 call QLog("return",I2S(IntegerTertiaryOp(IsUnitInRangeXY(king,LoadReal(udg_NzLedger,-25228,107),LoadReal(udg_NzLedger,-25228,117),150.),1,0)))
 call SetUnitPosition(king,LoadReal(udg_NzLedger,-25009,1),LoadReal(udg_NzLedger,-25009,2))
 call AtlasChat("-worldmap")
 call QLog("chart",I2S(IntegerTertiaryOp(BlzFrameIsVisible(LoadFrameHandle(udg_NzLedger,-24820,0)),1,0)))
elseif t==1117 then
 call QLog("frame","101_stand")
elseif t==1130 then
 call SurveyChartHide()
 set b=-25247
 call QPhotos(47)
 call SetCameraField(CAMERA_FIELD_TARGET_DISTANCE,1260.,0.)
 call SetCameraPosition(LoadReal(udg_NzLedger,b,100),LoadReal(udg_NzLedger,b,110))
 call AtlasChat("-envoy 29 47 aid")
elseif t==1155 then
 call QLog("frame","102_stand")
elseif t==1170 then
 call DCRemoteOrder("-recall 29")
 call AtlasChat("-envoy 6 47 levy")
elseif t==1195 then
 call QLog("frame","103_stand")
elseif t==1210 then
 call DCRemoteOrder("-recall 6")
 call QLog("done","complete")
 call PauseTimer(GetExpiredTimer())''')
# Each dispatch fires other subsystems as well. Execute each in its own JASS thread to avoid the per-thread opcode limit.
s=s.replace('function QSample takes', '''function QOne takes nothing returns nothing
call QVisits(LoadInteger(udg_NzLedger,-25009,20),LoadInteger(udg_NzLedger,-25009,21))
endfunction
function QSample takes''').replace('call QVisits(n,u*15+i)','call SaveInteger(udg_NzLedger,-25009,20,n)\n  call SaveInteger(udg_NzLedger,-25009,21,u*15+i)\n  call ExecuteFunc("QOne")')
exec(compile(s,str(work/'trial.py'),'exec'))

