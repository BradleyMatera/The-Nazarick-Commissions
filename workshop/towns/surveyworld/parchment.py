from geography import *
def make():
 im=Image.open(Path.home()/'Downloads/dik8iw6-2e81c264-cf30-4f0b-adb5-1bce6e6ac037.png').convert('RGB')
 l,t,r,b=170,459,3600,2500
 scale=(im.width/3775,im.height/2670);im=im.crop(tuple(round(x*scale[j%2]) for j,x in enumerate((l,t,r,b)))).resize((2048,1024),Image.Resampling.LANCZOS)
 paths=[]
 for j in range(2):
  for k in range(2):
   name=f'Townscape\\WorldParchment{j}{k}.blp';paths.append(name);(out/name).write_bytes(blp(im.crop((1024*k,512*j,1024*(k+1),512*(j+1)))))
 return paths
def runtime():
 txt=r'''function SurveyChartHide takes nothing returns nothing
local framehandle panel=LoadFrameHandle(udg_NzLedger,-24820,0)
if panel!=null then
 call BlzFrameSetVisible(panel,false)
endif
set panel=null
endfunction
function SurveyChartPick takes nothing returns nothing
local integer id=LoadInteger(udg_NzLedger,-24821,GetHandleId(BlzGetTriggerFrame()))
call SurveyChartHide()
if id>0 then
 call WorldSurveyRead(id)
endif
endfunction
function SurveyChart takes nothing returns nothing
local framehandle panel=LoadFrameHandle(udg_NzLedger,-24820,0)
local framehandle g
local trigger click
if panel!=null then
 call BlzFrameSetVisible(panel,not BlzFrameIsVisible(panel))
 set panel=null
 return
endif
set panel=BlzCreateFrameByType("FRAME","SurveyParchment",BlzGetOriginFrame(ORIGIN_FRAME_GAME_UI,0),"",0)
call BlzFrameSetAbsPoint(panel,FRAMEPOINT_TOPLEFT,.02,.536)
call BlzFrameSetSize(panel,.76,.465)
call BlzFrameSetLevel(panel,14)
call SaveFrameHandle(udg_NzLedger,-24820,0,panel)
set click=CreateTrigger()
call TriggerAddAction(click,function SurveyChartPick)
'''
 for j in range(2):
  for k in range(2):
   txt+=f'set g=BlzCreateFrameByType("BACKDROP","SurveySheet{j}{k}",panel,"",0)\ncall BlzFrameSetAbsPoint(g,FRAMEPOINT_TOPLEFT,{.02+.38*k:.5f},{.536-.226*j:.5f})\ncall BlzFrameSetSize(g,.38,.226)\ncall BlzFrameSetTexture(g,"Townscape\\\\WorldParchment{j}{k}.blp",0,true)\n'
 for ix,(n,(x,y)) in enumerate(places.items(),1):
  px=.02+.76*(x-170)/3430;py=.536-.452*(y-459)/2041
  txt+=f'set g=BlzCreateFrameByType("BUTTON","SurveyStop{ix}",panel,"",0)\ncall BlzFrameSetAbsPoint(g,FRAMEPOINT_CENTER,{px:.5f},{py:.5f})\ncall BlzFrameSetSize(g,.011,.011)\ncall BlzTriggerRegisterFrameEvent(click,g,FRAMEEVENT_CONTROL_CLICK)\ncall SaveInteger(udg_NzLedger,-24821,GetHandleId(g),{ix})\n'
 txt+=r'''set g=BlzCreateFrameByType("TEXT","SurveyCaption",panel,"",0)
call BlzFrameSetAbsPoint(g,FRAMEPOINT_TOPLEFT,.025,.079)
call BlzFrameSetText(g,"Golden Luke's New World  |  Select a settlement mark to locate it in play.")
call BlzFrameSetScale(g,.82)
set g=BlzCreateFrameByType("GLUETEXTBUTTON","SurveyClose",panel,"ScriptDialogButton",0)
call BlzFrameSetAbsPoint(g,FRAMEPOINT_TOPRIGHT,.78,.081)
call BlzFrameSetSize(g,.080,.027)
call BlzFrameSetText(g,"Close")
call BlzTriggerRegisterFrameEvent(click,g,FRAMEEVENT_CONTROL_CLICK)
call BlzFrameSetVisible(panel,true)
set click=null
set g=null
set panel=null
endfunction
'''
 return txt

