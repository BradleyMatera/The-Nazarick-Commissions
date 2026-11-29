from province_game import *
def diagnostic(script):
 workers=re.findall(r"BlzSetUnitSkin\(u,'(wC\d\d)'\)\s+call SaveUnitHandle\(udg_NzLedger,(-?\d+),60,u\)",script);assert len(workers)==56
 steps=[]
 for n,(raw,bank) in enumerate(workers):
  steps+=["set u=LoadUnitHandle(udg_NzLedger,"+bank+",60)",f"if u!=null and BlzGetUnitSkin(u)=='{raw}' and GetWidgetLife(u)>.405 then","    set fits=fits+1","    set old=LoadInteger(udg_NzLedger,GetHandleId(u),-22405)","    if GetUnitCurrentOrder(u)==0 then","        call ProvinceGreeting(u)","        if LoadInteger(udg_NzLedger,GetHandleId(u),-22405)==old+1 then","            set moving=moving+1","        endif","        set idle=idle+1","    endif","endif"]
 checks=[]
 for j in range(0,56,8):
  # Bound each callback's instruction count. Keep the three totals across blocks.
  body=['local unit u','local integer old','local integer fits=LoadInteger(udg_NzLedger,-22568,0)','local integer idle=LoadInteger(udg_NzLedger,-22568,1)','local integer moving=LoadInteger(udg_NzLedger,-22568,2)']+steps[j*12:(j+8)*12]+['call SaveInteger(udg_NzLedger,-22568,0,fits)','call SaveInteger(udg_NzLedger,-22568,1,idle)','call SaveInteger(udg_NzLedger,-22568,2,moving)','set u=null']
  checks.append(jf('PVWorkers'+str(j//8),'nothing','\n'.join(body)))
 assert len(steps)==56*12
 live='''local integer id=1
local integer b
local integer found=0
local integer equipped=0
local unit u
loop
    exitwhen id>60
    set b=-12100-id
    set u=LoadUnitHandle(udg_NzLedger,-12000,id)
    if u!=null and LoadInteger(udg_NzLedger,GetHandleId(u),-12000)==id and LoadInteger(udg_NzLedger,-22401,LoadInteger(udg_NzLedger,-22400,BlzGetUnitSkin(u)))==1 then
        set found=found+1
        if GetUnitAbilityLevel(u,LoadInteger(udg_NzLedger,b,10))>0 and GetUnitAbilityLevel(u,LoadInteger(udg_NzLedger,b,11))>0 then
            set equipped=equipped+1
        endif
    endif
    set id=id+1
endloop
call PVLog("placed",I2S(found)+" / "+I2S(equipped))
'''+''.join('call ExecuteFunc("PVWorkers'+str(i)+'")\n' for i in range(7))+'''call PVLog("workers",I2S(LoadInteger(udg_NzLedger,-22568,0))+" / "+I2S(LoadInteger(udg_NzLedger,-22568,1))+" / "+I2S(LoadInteger(udg_NzLedger,-22568,2)))
set u=null'''
 checks.append(jf('PVWorld','nothing',live))
 return ''.join(checks)
def street():
 return r'''function PVStreet takes nothing returns nothing
    local integer stage=LoadInteger(udg_NzLedger,-22567,0)
    local integer id=9
    local unit u
    local integer page=0
    local integer part=0
    local integer key=0
    if stage>=24 then
        call HouseButton(75)
        call VaultReturn()
        call PauseTimer(GetExpiredTimer())
        call DestroyTimer(GetExpiredTimer())
        call TimerStart(CreateTimer(),.28,true,function PVTrial)
        return
    endif
    if stage>=8 then
        set page=(stage-8)/4
        set part=ModuloInteger(stage-8,4)
        set key='NZ11'
        if page==1 then
            set key='tU09'
        elseif page==2 then
            set key='NZMM'
        elseif page==3 then
            set key='nzB8'
        endif
        if stage==8 then
            call VaultEnter()
        endif
        if part==0 then
            call HouseShow(LoadInteger(udg_NzLedger,-22400,key))
            call HouseButton(73)
        elseif part==2 then
            call HouseButton(73)
        else
            call PVLog("frame",I2S(810+page*2+(part-1)/2)+"_stand")
        endif
        call SaveInteger(udg_NzLedger,-22567,0,stage+1)
        return
    endif
    if stage/2==1 then
        set id=18
    elseif stage/2==2 then
        set id=3
    elseif stage/2==3 then
        set id=12
    endif
    set u=LoadUnitHandle(udg_NzLedger,-12000,id)
    call SetCameraField(CAMERA_FIELD_ROTATION,90.,0.)
    call SetCameraField(CAMERA_FIELD_ANGLE_OF_ATTACK,320.,0.)
    call SetCameraField(CAMERA_FIELD_TARGET_DISTANCE,865.,0.)
    call SetCameraField(CAMERA_FIELD_ZOFFSET,58.,0.)
    call SetCameraPosition(GetUnitX(u),GetUnitY(u))
    if ModuloInteger(stage,2)==1 then
        call PVLog("frame",I2S(800+stage/2)+"_stand")
    endif
    call SaveInteger(udg_NzLedger,-22567,0,stage+1)
    set u=null
endfunction
'''

