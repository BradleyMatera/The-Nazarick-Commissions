function VaultChoice takes boolean condition, string yes, string no returns string
    if condition then
        return yes
    endif
    return no
endfunction
function VaultDraw takes nothing returns nothing
    local integer j=1
    local integer row=0
    local integer matches=0
    local integer page=VaultGet(10)
    local integer category=VaultGet(11)
    local integer selected=VaultGet(12)
    local integer dest=VaultGet(13)
    local integer side=VaultGet(14)
    local integer bank
    local string query=LoadStr(udg_NzLedger,-14500,30)
    local string label
    local string target="Training floor"
    loop
        exitwhen j>VaultGet(99)
        set bank=-14600-j
        if (category==0 or LoadInteger(udg_NzLedger,bank,2)==category) and VaultMatches(LoadStr(udg_NzLedger,bank,1),query) then
            if matches>=page*6 and row<6 then
                set row=row+1
                call VaultSet(100+row,j)
                call BlzFrameSetVisible(VaultFrame(row),true)
                set label=LoadStr(udg_NzLedger,bank,1)
                if StringLength(label)>29 then
                    set label=SubString(label,0,27)+"..."
                endif
                call BlzFrameSetText(VaultFrame(row),label)
            endif
            set matches=matches+1
        endif
        set j=j+1
    endloop
    call VaultSet(81,matches)
    loop
        exitwhen row>=6
        set row=row+1
        call VaultSet(100+row,0)
        call BlzFrameSetVisible(VaultFrame(row),false)
    endloop
    call BlzFrameSetText(VaultFrame(19),"Batch x"+I2S(VaultGet(15)))
    call BlzFrameSetText(VaultFrame(41),I2S(matches)+" names  |  "+I2S(page+1)+" / "+I2S(IMaxBJ(1,(matches+5)/6)))
    set bank=-14600-selected
    if selected>0 then
        call BlzFrameSetTexture(VaultFrame(43),LoadStr(udg_NzLedger,bank,5),0,true)
        call BlzFrameSetText(VaultFrame(42),"|cffffdf9d"+LoadStr(udg_NzLedger,bank,1)+"|r|n"+LoadStr(udg_NzLedger,bank,4))
    else
        call BlzFrameSetTexture(VaultFrame(43),"Sanctum\\Reliquary.blp",0,true)
        call BlzFrameSetText(VaultFrame(42),"Select a name from the register.")
    endif
    if dest==16 then
        set target="Entry beacon"
    elseif dest>0 then
        set target=NzRegionName(dest-1)
    endif
    call BlzFrameSetText(VaultFrame(16),target)
    call BlzFrameSetText(VaultFrame(17),VaultChoice(side==0,"Allied",VaultChoice(side==1,"Hostile","Civilian")))
    call BlzFrameSetText(VaultFrame(18),"Summon x"+I2S(VaultGet(15)))
    call BlzFrameSetText(VaultFrame(44),LoadStr(udg_NzLedger,-14500,31))
endfunction
function VaultOpen takes integer category returns nothing
    if not VaultInside(gg_unit_U000_0163) then
        return
    endif
    call VaultSet(11,category)
    call VaultSet(10,0)
    call VaultSet(12,0)
    call SaveStr(udg_NzLedger,-14500,30,"")
    call BlzFrameSetText(VaultFrame(51),"")
    call BlzFrameSetVisible(VaultFrame(0),true)
    call VaultDraw()
endfunction
function VaultMenu takes integer page returns nothing
    local dialog d=LoadDialogHandle(udg_NzLedger,0,30)
    local integer j=0
    call VaultClose()
    call DialogClear(d)
    call FlushChildHashtable(udg_NzLedger,7)
    if page>=1 and page<=3 then
        call DialogSetMessage(d,"Astral dispatch | choose a destination")
        set j=(page-1)*6
        loop
            exitwhen j>=page*6 or j>=17
            if j==0 then
                call NzButton(d,"Training floor",9300+j)
            elseif j==16 then
                call NzButton(d,"Entry beacon",9300+j)
            else
                call NzButton(d,NzRegionName(j-1),9300+j)
            endif
            set j=j+1
        endloop
        call NzButton(d,"More destinations",9320+ModuloInteger(page,3)+1)
    elseif page==7 then
        call DialogSetMessage(d,"Wardrobe | fit the original campaign guardian")
        call NzButton(d,"Albedo | fit native-rig study",9360)
        call NzButton(d,"Cocytus | fit native-rig study",9361)
        call NzButton(d,"Restore both campaign appearances",9362)
    elseif page==5 then
        call DialogSetMessage(d,"Clear all summons sent out from this room?")
        call NzButton(d,"Dismiss deployed units",9346)
    else
        call DialogSetMessage(d,"Crucible | Hits: "+I2S(VaultGet(78))+" | Damage: "+I2S(VaultGet(79)))
        call NzButton(d,"Place an enduring target",9340)
        call NzButton(d,"Restore health, mana and cooldowns",9341)
        call NzButton(d,"Reset the training floor",9342)
        call NzButton(d,"Recall deployed summons...",9345)
        call NzButton(d,"Season encounters and outcomes",9343)
        call NzButton(d,"Command directory",9344)
        call NzButton(d,"Dispatch guardians and maids",9347)
        call NzButton(d,"Campaign wardrobe",9351)
    endif
    call NzButton(d,"Back to the register",9348)
    call DialogDisplay(Player(5),d,true)
    set d=null
endfunction
function VaultMenuClick takes nothing returns nothing
    local integer a=VaultGet(83)
    if a==9350 then
        call VaultEnter()
        call VaultOpen(0)
    elseif not VaultInside(gg_unit_U000_0163) then
        return
    elseif a>=9300 and a<=9316 then
        call VaultSet(13,a-9300)
        call BlzFrameSetVisible(VaultFrame(0),true)
        call VaultDraw()
    elseif a>=9321 and a<=9323 then
        call VaultMenu(a-9320)
    elseif a==9340 then
        if VaultSpawn(VaultGet(99)+1,0,1,1)>0 then
            call VaultClose()
            call SelectUnitForPlayerSingle(gg_unit_U000_0163,Player(5))
            call NzSay("Practice target ready. Aim near its label. Use -lab and Trial controls to see your hits.")
        else
            call NzSay("No room for another target. Reset the training floor or recall deployed summons to free space.")
            call VaultMenu(0)
        endif
    elseif a==9341 then
        call VaultHeal()
        call VaultMenu(0)
    elseif a==9342 then
        call VaultClear(false)
        call VaultMenu(0)
    elseif a==9345 then
        call VaultMenu(5)
    elseif a==9346 then
        call VaultClear(true)
        call VaultMenu(0)
    elseif a==9351 then
        call VaultMenu(7)
    elseif a>=9360 and a<=9362 then
        if a==9360 then
            call BlzSetUnitSkin(LoadUnitHandle(udg_NzLedger,4,1),'sP01')
        elseif a==9361 then
            call BlzSetUnitSkin(LoadUnitHandle(udg_NzLedger,4,4),'sP03')
        else
            call BlzSetUnitSkin(LoadUnitHandle(udg_NzLedger,4,1),'N000')
            call BlzSetUnitSkin(LoadUnitHandle(udg_NzLedger,4,4),'N001')
        endif
        call VaultMenu(7)
    elseif a==9343 then
        call AtlasMenu(8100)
    elseif a==9344 then
        call AtlasMenu(8000)
    elseif a==9347 then
        call DCBoard(7000)
    else
        call BlzFrameSetVisible(VaultFrame(0),true)
        call VaultDraw()
    endif
endfunction
function VaultAct takes nothing returns nothing
    local framehandle f=BlzGetTriggerFrame()
    local integer k=LoadInteger(udg_NzLedger,-14504,GetHandleId(f))
    local integer n
    if GetTriggerPlayer()!=Player(5) then
        return
    endif
    if k==60 then
        if not VaultInside(gg_unit_U000_0163) then
            call VaultEnter()
        endif
        call VaultOpen(0)
        return
    elseif not VaultInside(gg_unit_U000_0163) then
        call VaultClose()
        return
    elseif k==51 or k==23 then
        call SaveStr(udg_NzLedger,-14500,30,StringCase(BlzFrameGetText(VaultFrame(51)),false))
        call VaultSet(10,0)
        call VaultSet(12,0)
    elseif k>=1 and k<=6 then
        call VaultSet(12,VaultGet(100+k))
    elseif k>=7 and k<=10 then
        call VaultOpen(k-7)
        return
    elseif k==11 then
        call VaultSet(10,IMaxBJ(0,VaultGet(10)-1))
    elseif k==12 then
        call VaultSet(10,IMinBJ(IMaxBJ(0,(VaultGet(81)-1)/6),VaultGet(10)+1))
    elseif k==16 then
        call VaultMenu(1)
        return
    elseif k==17 then
        call VaultSet(14,ModuloInteger(VaultGet(14)+1,3))
    elseif k==18 then
        if VaultGet(12)==0 then
            call SaveStr(udg_NzLedger,-14500,31,"Choose a unit first.")
        else
            set n=VaultSpawn(VaultGet(12),VaultGet(13),VaultGet(14),VaultGet(15))
            call SaveStr(udg_NzLedger,-14500,31,I2S(n)+" summoned. Capacity: 96 living specimens.")
        endif
    elseif k==19 then
        call VaultSet(15,IntegerTertiaryOp(VaultGet(15)==1,3,IntegerTertiaryOp(VaultGet(15)==3,6,1)))
    elseif k==20 then
        call VaultMenu(0)
        return
    elseif k==21 then
        call VaultReturn()
        return
    elseif k==22 then
        call VaultClose()
        return
    endif
    call VaultDraw()
    set f=null
endfunction
function VaultElement takes string typeName,string templateName,integer k,real x,real y,real w,real h,string label returns nothing
    local framehandle parent=VaultFrame(0)
    local framehandle f
    local trigger t
    if k==0 or k==60 then
        set parent=BlzGetOriginFrame(ORIGIN_FRAME_GAME_UI,0)
    endif
    if templateName!="" then
        set f=BlzCreateFrame(templateName,parent,0,14500+k)
    else
        set f=BlzCreateFrameByType(typeName,"Vault"+I2S(k),parent,"",14500+k)
    endif
    call SaveFrameHandle(udg_NzLedger,-14501,k,f)
    call BlzFrameSetAbsPoint(f,FRAMEPOINT_TOPLEFT,x,y)
    call BlzFrameSetSize(f,w,h)
    if typeName=="BACKDROP" then
        call BlzFrameSetTexture(f,label,0,true)
    else
        call BlzFrameSetText(f,label)
    endif
    if typeName=="BUTTON" or typeName=="EDITBOX" then
        set t=CreateTrigger()
        call SaveInteger(udg_NzLedger,-14504,GetHandleId(f),k)
        if typeName=="EDITBOX" then
            call BlzTriggerRegisterFrameEvent(t,f,FRAMEEVENT_EDITBOX_TEXT_CHANGED)
            call BlzTriggerRegisterFrameEvent(t,f,FRAMEEVENT_EDITBOX_ENTER)
        else
            call BlzTriggerRegisterFrameEvent(t,f,FRAMEEVENT_CONTROL_CLICK)
        endif
        call TriggerAddAction(t,function VaultAct)
    endif
    set f=null
    set parent=null
    set t=null
endfunction
function VaultSelected takes nothing returns nothing
    local integer raw=GetUnitTypeId(GetTriggerUnit())
    if GetTriggerPlayer()!=Player(5) then
        return
    endif
    if raw=='sH00' then
        call VaultEnter()
        call VaultOpen(0)
    elseif VaultInside(gg_unit_U000_0163) then
        if raw>='sH01' and raw<='sH03' then
            call VaultOpen(raw-'sH00')
        elseif raw=='sH04' then
            call VaultMenu(1)
        elseif raw=='sH05' then
            call VaultMenu(0)
        endif
    endif
endfunction
