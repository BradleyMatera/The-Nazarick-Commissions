from plan import centers
tours={0:[('Well and common',-45,275,1450),('Goblin stockade',875,-940,1500),('Barley and windmill',-940,1050,2300)],1:[('Adventurers’ Guild',440,-620,1580),('Burial ground',-1540,1340,2150),('Potion shops',1690,880,1450)],6:[('Royal residence',-975,1200,1930),('Blue Rose quarter',655,1010,1740),('Canal depots',670,-1020,1810)]}
tours[6][2]=('Canal quays and bridges',650,-1575,1660)
def integrate(s):
 code=r'''function StreetWatchEnd takes nothing returns nothing
    local timer t=LoadTimerHandle(udg_NzLedger,-23180,1)
    local fogmodifier f=LoadFogModifierHandle(udg_NzLedger,-23180,2)
    if t==null then
        return
    endif
    call PauseTimer(t)
    call DestroyTimer(t)
    call FogModifierStop(f)
    call DestroyFogModifier(f)
    call RemoveSavedHandle(udg_NzLedger,-23180,1)
    call RemoveSavedHandle(udg_NzLedger,-23180,2)
    call RemoveSavedInteger(udg_NzLedger,-23180,3)
    if GetLocalPlayer()==Player(5) then
        call SetCameraField(CAMERA_FIELD_TARGET_DISTANCE,LoadReal(udg_NzLedger,-23181,0),.3)
        call SetCameraField(CAMERA_FIELD_ANGLE_OF_ATTACK,LoadReal(udg_NzLedger,-23181,1)*bj_RADTODEG,.3)
        call SetCameraField(CAMERA_FIELD_ROTATION,LoadReal(udg_NzLedger,-23181,2)*bj_RADTODEG,.3)
        call SetCameraField(CAMERA_FIELD_ZOFFSET,LoadReal(udg_NzLedger,-23181,3),.3)
        call PanCameraToTimed(LoadReal(udg_NzLedger,-23181,4),LoadReal(udg_NzLedger,-23181,5),.3)
    endif
    set t=null
    set f=null
endfunction
function StreetWatch takes integer r, integer part returns nothing
    local integer b=-23100-r
    local timer t=LoadTimerHandle(udg_NzLedger,-23180,1)
    local fogmodifier f=LoadFogModifierHandle(udg_NzLedger,-23180,2)
    local unit c=LoadUnitHandle(udg_NzLedger,4,LoadInteger(udg_NzLedger,b,22))
    local real x=LoadReal(udg_NzLedger,b,310+part)
    local real y=LoadReal(udg_NzLedger,b,320+part)
    local real distance=LoadReal(udg_NzLedger,b,330+part)
    if LoadInteger(udg_NzLedger,b,22)==0 and not IsUnitInRangeXY(gg_unit_U000_0163,NzRegionX(r),NzRegionY(r),3800.) then
        call NzSay("Dispatch an officer here or bring Ainz to the district first.")
        return
    endif
    if part==3 then
        if c==null then
            set c=gg_unit_U000_0163
        endif
        set x=GetUnitX(c)
        set y=GetUnitY(c)
        set distance=1380.
    endif
    if t==null then
        set t=CreateTimer()
        call SaveTimerHandle(udg_NzLedger,-23180,1,t)
        if GetLocalPlayer()==Player(5) then
            call SaveReal(udg_NzLedger,-23181,0,GetCameraField(CAMERA_FIELD_TARGET_DISTANCE))
            call SaveReal(udg_NzLedger,-23181,1,GetCameraField(CAMERA_FIELD_ANGLE_OF_ATTACK))
            call SaveReal(udg_NzLedger,-23181,2,GetCameraField(CAMERA_FIELD_ROTATION))
            call SaveReal(udg_NzLedger,-23181,3,GetCameraField(CAMERA_FIELD_ZOFFSET))
            call SaveReal(udg_NzLedger,-23181,4,GetCameraTargetPositionX())
            call SaveReal(udg_NzLedger,-23181,5,GetCameraTargetPositionY())
        endif
    else
        call FogModifierStop(f)
        call DestroyFogModifier(f)
    endif
    set f=CreateFogModifierRadius(Player(5),FOG_OF_WAR_VISIBLE,x,y,1600.,true,false)
    call SaveInteger(udg_NzLedger,-23180,3,r+1)
    call FogModifierStart(f)
    call SaveFogModifierHandle(udg_NzLedger,-23180,2,f)
    if GetLocalPlayer()==Player(5) then
        call SetCameraField(CAMERA_FIELD_ROTATION,90.,.32)
        call SetCameraField(CAMERA_FIELD_ANGLE_OF_ATTACK,317.,.32)
        call SetCameraField(CAMERA_FIELD_TARGET_DISTANCE,distance,.32)
        call SetCameraField(CAMERA_FIELD_ZOFFSET,60.,.32)
        call PanCameraToTimed(x,y,.32)
    endif
    call TimerStart(t,18.,false,function StreetWatchEnd)
    call NzSay(NzRegionName(r)+" | "+LoadStr(udg_NzLedger,b,300+part)+". Type -leavewatch to return early.")
    set c=null
    set t=null
    set f=null
endfunction
'''
 for r,parts in tours.items():
  bank=-23100-r;lines=[]
  for j,(label,dx,dy,d) in enumerate(parts):
   for base,v in [(310,centers[r][0]+dx),(320,centers[r][1]+dy),(330,d)]:lines.append(f'call SaveReal(udg_NzLedger,{bank},{base+j},{v}.)')
   lines.append(f'call SaveStr(udg_NzLedger,{bank},{300+j},"{label.replace(chr(8217),chr(39))}")')
  lines.append(f'call SaveStr(udg_NzLedger,{bank},303,"Delegation position")')
  pos=s.index('set u=null',s.index('function StreetSeed'+str(r)+' takes'));s=s[:pos]+'\n'.join(lines)+'\n'+s[pos:]
 s=s.replace('function StreetOutcome takes',code+'function StreetOutcome takes')
 s=s.replace('        call RemoveSavedInteger(udg_NzLedger,b,22)','        if LoadInteger(udg_NzLedger,-23180,3)==r+1 then\n            call StreetWatchEnd()\n        endif\n        call RemoveSavedInteger(udg_NzLedger,b,22)')
 s=s.replace('        call NzButton(d,"Visit public counter",7167)','        call NzButton(d,"District streets and services",7168)')
 s=s.replace('    elseif action==7167 and StreetCity(r) then','''    elseif action==7168 and StreetCity(r) then
        call DialogSetMessage(d,NzRegionName(r)+" | Street watch")
        loop
            exitwhen j>=4
            call NzButton(d,LoadStr(udg_NzLedger,-23100-r,300+j),7130+j)
            set j=j+1
        endloop
        call NzButton(d,"Use public counter",7167)
        call NzButton(d,"Return camera",7134)
        call NzButton(d,"District board",7010+r)
    elseif action>=7130 and action<=7133 and StreetCity(r) then
        call StreetWatch(r,action-7130)
        return
    elseif action==7134 then
        call StreetWatchEnd()
        return
    elseif action==7167 and StreetCity(r) then''')
 s=s.replace('    if cmd=="-streets" or cmd=="-provisions" then','''    if s=="-leavewatch" then
        call StreetWatchEnd()
    elseif cmd=="-watchtown" then
        if (n==1 or n==2 or n==7) and arg==I2S(n) and DCArg(s,3)=="" and (DCArg(s,2)=="" or DCArg(s,2)=="1" or DCArg(s,2)=="2" or DCArg(s,2)=="3" or DCArg(s,2)=="4") then
            call StreetWatch(n-1,IMaxBJ(0,S2I(DCArg(s,2))-1))
        else
            call NzSay("Use -watchtown DISTRICT VIEW. Choose district 1, 2 or 7 and view 1 to 4.")
        endif
    elseif cmd=="-streets" or cmd=="-provisions" then''')
 return s

