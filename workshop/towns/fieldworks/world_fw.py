from signals_fw import *
labels=['Bake trail rations','Sound the challenge gong','Scout the western hollow','Open the hospice beds','Lead the reserve vigil','Unseal a border dispatch']
descriptions=['Send one store of bread to Carne.','Ward the assigned officer for 1,400 damage for eight seconds.','Reveal the western pass for 35 seconds.','Restore 35% of the assigned officer’s maximum life.','Restore 30% of the assigned officer’s maximum mana.','Send a signed clearance to E-Rantel and reveal its outer approach for 35 seconds.']
def quote(s):return '"'+s.replace('’',"'")+'"'
def layout(script):
 world=bytearray((start/'war3map.w3e').read_bytes());a=np.frombuffer(world,np.uint8,offset=len(world)-481*481*7).reshape(481,481,7);orig=a.copy()
 path=np.frombuffer((start/'war3map.wpm').read_bytes()[16:],np.uint8).reshape(1920,1920)
 old=json.loads((prior/'layout.json').read_text())
 scene=[(x,y) for r,n,x,y,_ in old['refits']]+[(x,y) for r,n,x,y,*_ in old['extra']]
 pts=[]
 yy,xx=np.mgrid[:481,:481];X=xx*128-30720;Y=yy*128-30720
 def paint(mask,idx,keep):
  old=a[:,:,4];ch=mask&((old&0xc0)==0)&np.isin(old&15,keep);old[ch]=(old[ch]&240)|idx
 def lane(px,py,qx,qy,w,t,keep):
  dx=qx-px;dy=qy-py;k=np.clip(((X-px)*dx+(Y-py)*dy)/max(1,dx**2+dy**2),0,1);paint((X-px-k*dx)**2+(Y-py-k*dy)**2<w*w,t,keep)
 for r in (2,8):
  cx,cy=centers[r]
  for j,(dx,dy) in enumerate(places[r]):
   gid=330+len(pts);section=script.split(f'function FSPost{gid} takes')[1].split('endfunction')[0]
   xs=[int(float(v)) for v in re.findall(r'SaveReal\(udg_NzLedger,-\d+,1[0-3],([-\d.]+)\)',section)];ys=[int(float(v)) for v in re.findall(r'SaveReal\(udg_NzLedger,-\d+,1[4-7],([-\d.]+)\)',section)]
   assert len(xs)==len(ys)==4
   walk=list(zip(xs,ys))
   candidates=[]
   for ox in range(-448,449,32):
    for oy in range(-384,321,32):
     x=cx+dx+ox;y=cy+dy+oy;col=(x+30720)//32;row=(y+30720)//32
     if (path[row-2:row+3,col-2:col+3]&2).any():continue
     if min(math.dist((x,y),p) for p in scene)<128 or min(math.dist((x,y),p) for p in walk)<100:continue
     candidates.append((math.hypot(ox-95,oy+60),x,y))
   _,x,y=min(candidates);pts.append((int(x),int(y)));near=min(walk,key=lambda p:math.dist((x,y),p))
   # Gravel where the residents work, with a narrow connection to the existing post.
   paint(((X-x)/180)**2+((Y-y)/134)**2<1,2 if r==2 else 6,[0,1,2,4,5,8,15])
   lane(x,y,*near,83,1 if r==2 else 8,[0,1,2,4,5,15])
 for r in (0,1,2,4,5,6,8):
  cx,cy=centers[r];m=re.search(rf'set post=CreateUnit\([^\n]+NzRegionX\({r}\)\+\(([-\d.]+)\),NzRegionY\({r}\)\+\(([-\d.]+)\)',script);px=cx+float(m[1]);py=cy+float(m[2]);v=np.array([cx-px,cy-py]);v=v/max(1,np.linalg.norm(v));qx,qy=np.array([px,py])+v*535
  keep=[0,1,2,4,5,15];lane(px,py,qx,qy,96,2 if r in (0,2,4) else 6,keep)
  paint(((X-px)/177)**2+((Y-py)/135)**2<1,1 if r in (0,2,4) else 8,keep)
 (stage/'war3map.w3e').write_bytes(world);(base/'sites.json').write_text(json.dumps(dict(stations=pts,tiles=int(np.any(a!=orig,axis=2).sum()))));return pts
def build():
 s=(start/'war3map.j').read_text(encoding='utf8');pts=layout(s)
 ob=parse((start/'war3map.w3u').read_bytes());d={r[1]:r for r in ob[1]}
 pre=['local unit u']
 for k,(name,(x,y)) in enumerate(zip(signals,pts)):
  raw=f'vQ0{k}';assert raw not in d;row=(d['vF00'][0],raw,list(d['vF00'][2]));patchrow(row,'uabi',3,'Avul');patchrow(row,'ussc',1,1.35);patchrow(row,'unam',3,labels[k]);patchrow(row,'umdl',3,'Townscape\\'+name+'.mdl');ob[1].append(row)
  key=-23100-330-k
  pre.extend([f"set u=CreateUnit(Player(PLAYER_NEUTRAL_PASSIVE),'{raw}',{x}.,{y}.,348.)",'call SetUnitInvulnerable(u,true)','call SetUnitPathing(u,false)','call BlzSetUnitFacingEx(u,348.)','call SetUnitScale(u,1.48,1.48,1.48)',f'call SaveInteger(udg_NzLedger,GetHandleId(u),-24501,{k+1})',f'call SaveUnitHandle(udg_NzLedger,{key},75,u)',f'call SaveStr(udg_NzLedger,{key},76,{quote(labels[k])})',f'call SaveStr(udg_NzLedger,{key},77,{quote(descriptions[k])})','call SetUnitAnimationByIndex(u,0)'])
 (stage/'war3map.w3u').write_bytes(pack(ob))
 pre+=['set u=null']
 defs='function FWInit takes nothing returns nothing\n'+'\n'.join(pre)+'\nendfunction\n'
 defs+=r'''function FWSignal takes integer b,integer stance returns nothing
    local unit u=LoadUnitHandle(udg_NzLedger,b,75)
    if u!=null then
        call SetUnitAnimationByIndex(u,stance)
    endif
    set u=null
endfunction
function FWClearSight takes nothing returns nothing
    local timer t=GetExpiredTimer()
    local integer k=GetHandleId(t)
    local fogmodifier f=LoadFogModifierHandle(udg_NzLedger,k,-23471)
    call FogModifierStop(f)
    call DestroyFogModifier(f)
    call RemoveSavedHandle(udg_NzLedger,k,-23471)
    call DestroyTimer(t)
    set f=null
    set t=null
endfunction
function FWSight takes real x,real y returns nothing
    local timer t=CreateTimer()
    local fogmodifier f=CreateFogModifierRadius(Player(5),FOG_OF_WAR_VISIBLE,x,y,1100.,true,false)
    call SaveFogModifierHandle(udg_NzLedger,GetHandleId(t),-23471,f)
    call FogModifierStart(f)
    call TimerStart(t,35.,false,function FWClearSight)
    set f=null
    set t=null
endfunction
function FWDeliver takes integer r,integer j returns boolean
    local integer k=DCKey(r)
    local integer b=-23100-IntegerTertiaryOp(r==2,330,333)-j
    local integer officer=LoadInteger(udg_NzLedger,k,1)
    local integer stock=LoadInteger(udg_NzLedger,50+r,31)
    local unit u=LoadUnitHandle(udg_NzLedger,4,officer)
    local unit site=LoadUnitHandle(udg_NzLedger,b,75)
    local boolean ok=false
    if (r!=2 and r!=8) or j<0 or j>2 then
        call NzSay("Choose district 3 or 9 and a post from 1 to 3.")
    elseif officer==0 or u==null or GetWidgetLife(u)<=.405 or LoadBoolean(udg_NzLedger,k,3) or LoadInteger(udg_NzLedger,-23100-r,25)<=0 then
        call NzSay("Complete a relief report and keep a living officer on an aid charter here.")
    elseif LoadReal(udg_NzLedger,-23100-r,78)>NzClock() then
        call NzSay("The porters are carrying the previous load. Ready in "+I2S(R2I(LoadReal(udg_NzLedger,-23100-r,78)-NzClock())+1)+" seconds.")
    elseif stock<1 then
        call NzSay("The district store is empty.")
    elseif r==8 and j==1 and (GetUnitState(u,UNIT_STATE_MAX_MANA)<=0. or GetUnitState(u,UNIT_STATE_MANA)>=GetUnitState(u,UNIT_STATE_MAX_MANA)-.05) then
        call NzSay("This officer has no missing mana. The vigil keeps its supplies.")
    elseif r==8 and j==0 and GetWidgetLife(u)>=BlzGetUnitMaxHP(u)-.05 then
        call NzSay("This officer is already at full health. The beds stay ready.")
    elseif r==2 and j==1 and LoadReal(udg_NzLedger,GetHandleId(u),8)>NzClock() and LoadReal(udg_NzLedger,GetHandleId(u),9)>=1400. then
        call NzSay("This officer already carries a ward at least as strong. The store stays in reserve.")
    elseif r==2 and j==0 and LoadInteger(udg_NzLedger,50,31)>=99 then
        call NzSay("Carne's storehouse is full.")
    else
        call SaveInteger(udg_NzLedger,50+r,31,stock-1)
        call SaveReal(udg_NzLedger,-23100-r,78,NzClock()+65.)
        if r==2 and j==0 then
            call SaveInteger(udg_NzLedger,50,31,LoadInteger(udg_NzLedger,50,31)+1)
        elseif r==2 and j==1 then
            if LoadReal(udg_NzLedger,GetHandleId(u),8)<=NzClock() or LoadReal(udg_NzLedger,GetHandleId(u),9)<1400. then
                call CompanyWard(u,1400.)
            endif
        elseif r==2 then
            call FWSight(GetUnitX(site),GetUnitY(site))
        elseif j==0 then
            call SetWidgetLife(u,GetWidgetLife(u)+.35*BlzGetUnitMaxHP(u))
        elseif j==1 then
            call SetUnitState(u,UNIT_STATE_MANA,GetUnitState(u,UNIT_STATE_MANA)+.30*GetUnitState(u,UNIT_STATE_MAX_MANA))
        else
            call SaveBoolean(udg_NzLedger,-23101,60,false)
            call SaveStr(udg_NzLedger,-23101,61,"A witnessed dispatch from the Slane border clears the relief escort notice.")
            call FWSight(NzRegionX(1)+1350.,NzRegionY(1)-750.)
        endif
        call SaveInteger(udg_NzLedger,b,79,LoadInteger(udg_NzLedger,b,79)+1)
        call NzFx("Abilities\\Spells\\Human\\Heal\\HealTarget.mdl",GetUnitX(site),GetUnitY(site),.75)
        call NzSay(NzName(officer)+" | "+LoadStr(udg_NzLedger,b,76)+". "+LoadStr(udg_NzLedger,b,77)+" One store issued.")
        set ok=true
    endif
    set u=null
    set site=null
    return ok
endfunction
'''
 def change(old,new):
  nonlocal s
  assert s.count(old)==1,(old,s.count(old));s=s.replace(old,new)
 change('function FSNews takes',defs+'function FSNews takes')
 change('        call SaveStr(udg_NzLedger,b,23,report)\n        set j=0','        call SaveStr(udg_NzLedger,b,23,report)\n        call FWSignal(b,stance)\n        set j=0')
 change('    call ExecuteFunc("FSListen")','    call ExecuteFunc("FWInit")\n    call ExecuteFunc("FSListen")\n    call CreateQuestBJ(bj_QUESTTYPE_OPT_DISCOVERED,"Local relief work","At Tob and the Slane border, read the signal pennants: teal welcomes, amber requests a witness, red closes the post. Select a work post, or open Local relief work on the dispatch board. Finish an aid report and keep an officer posted to fund a local job for one store. Type -relief 3 or -relief 9 for the menu.","ReplaceableTextures\\\\CommandButtons\\\\BTNScroll.blp")')
 change('        call NzButton(d,"Use public counter",7167)','        if r==2 or r==8 then\n            call NzButton(d,"Local relief work",7140)\n        endif\n        call NzButton(d,"Use public counter",7167)')
 change('    elseif action==7167 and StreetCity(r) then','''    elseif action==7140 and (r==2 or r==8) then
        call DialogSetMessage(d,NzRegionName(r)+" | Choose a post to inspect. Stores: "+I2S(LoadInteger(udg_NzLedger,50+r,31)))
        loop
            exitwhen j==3
            call NzButton(d,LoadStr(udg_NzLedger,-23100-IntegerTertiaryOp(r==2,330,333)-j,76),7141+j)
            set j=j+1
        endloop
        call NzButton(d,"Back to streets",7168)
    elseif action>=7141 and action<=7143 and (r==2 or r==8) then
        set j=action-7141
        set k=-23100-IntegerTertiaryOp(r==2,330,333)-j
        call DialogSetMessage(d,LoadStr(udg_NzLedger,k,52)+"|n"+LoadStr(udg_NzLedger,k,77)+"|nStores issued here: "+I2S(LoadInteger(udg_NzLedger,k,79))+". One district load every 65 seconds.")
        call NzButton(d,"Deliver one store",7144+j)
        call NzButton(d,"Back to work orders",7140)
    elseif action>=7144 and action<=7146 and (r==2 or r==8) then
        call FWDeliver(r,action-7144)
        return
    elseif action==7167 and StreetCity(r) then''')
 change('function WorldAudience takes nothing returns nothing\n    local unit u=GetTriggerUnit()\n    if',"""function WorldAudience takes nothing returns nothing
    local unit u=GetTriggerUnit()
    local integer work=LoadInteger(udg_NzLedger,GetHandleId(u),-24501)
    if work>=1 and work<=6 then
        call SaveInteger(udg_NzLedger,-11001,3,IntegerTertiaryOp(work<=3,2,8))
        call DCBoard(7141+ModuloInteger(work-1,3))
    elseif""")
 change('    if s=="-leavewatch" then','''    if cmd=="-relief" then
        if (arg=="3" or arg=="9") and DCArg(s,3)=="" then
            if DCArg(s,2)=="" then
                call SaveInteger(udg_NzLedger,-11001,3,n-1)
                call DCBoard(7140)
            elseif DCArg(s,2)=="1" or DCArg(s,2)=="2" or DCArg(s,2)=="3" then
                call FWDeliver(n-1,S2I(DCArg(s,2))-1)
            else
                call NzSay("Use -relief 3 or -relief 9 to inspect the three jobs.")
            endif
        else
            call NzSay("Use -relief 3 for Tob or -relief 9 for Slane.")
        endif
    elseif s=="-leavewatch" then''')
 (stage/'war3map.j').write_bytes(enc(s));compilej(stage/'war3map.j')
 wc=(start/'war3map.wct').read_bytes();k=wc.index(b'function NzSay ');body=enc(s[s.index('function NzSay '):s.index('function InitCustomTriggers ')].strip())+bytes(1);(stage/'war3map.wct').write_bytes(wc[:k-4]+i(len(body))+body)
 imp=(start/'war3map.imp').read_bytes();assets=['Townscape\\'+n+'.mdx' for n in signals];assert all(z(n) not in imp for n in assets);(stage/'war3map.imp').write_bytes(imp[:4]+i(struct.unpack_from('<I',imp,4)[0]+len(assets))+imp[8:]+b''.join(b'\r'+z(n) for n in assets))
 assert sha(active)==(base/'seed').read_text()
 shutil.copyfile(active,candidate);h=opened(candidate,False)
 try:
  for p in stage.rglob('*'):
   if p.is_file():assert add(h,str(p),str(p.relative_to(stage)).encode(),0x80000200,2,2)
 finally:cl(h)
if __name__=='__main__':build()

