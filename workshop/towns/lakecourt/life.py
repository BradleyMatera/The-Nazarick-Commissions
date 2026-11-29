from land import *
from receptions import register
from writs import writs
clans=['Green Claw','Red Eye','Dragon Tusk','Razor Tail','Small Fang']
sat=[(-815,690,'Shrine mat attendant','tU11'),(900,595,'Practice ring veteran','NZ14'),(1810,-410,'Ferry tally keeper','NZ15'),(-1610,-620,'Smokehouse lookout','NZ17')]
points={4:[(80,-215),(580,-150),(-225,-750),(470,-810)],5:[(-700,440),(-1030,505),(-920,160),(-1355,310)]}
post={4:(1248,-352),5:(-2304,2304)}
def q(x):return '"'+x.replace('’',"'").replace('"',"'")+'"'
def fn(name,body):return 'function '+name+' takes nothing returns nothing\n'+body+'\nendfunction\n'
def seed(path,r,anchors):
 b=-23100-r;cx,cy=centers[r];a=['local unit u'];locals0=['Green Claw fish warden','Council reed messenger','Breeding-pen keeper'] if r==4 else ['Audience guard','Academy courier','Knights’ quartermaster']
 def save(ty,k,v):a.append(f'call Save{ty}(udg_NzLedger,{b},{k},{v})')
 def resident(k,x,y,base,skin,n):
  a.extend([f"set u=CreateUnit(Player(PLAYER_NEUTRAL_PASSIVE),'{base}',{x}.,{y}.,255.)",f"call BlzSetUnitSkin(u,'{skin}')",f'call BlzSetUnitName(u,{q(n)})','call SetUnitInvulnerable(u,true)','call SetUnitAcquireRange(u,0.)','call SetUnitMoveSpeed(u,310.)'])
  a.extend(['call SetUnitCreepGuard(u,false)','call RemoveGuardPosition(u)'])
  save('UnitHandle',k,'u')
 for j,(dx,dy) in enumerate(points[r]):
  x,y=anchors[j];save('Real',10+j,f'{x}.');save('Real',14+j,f'{y}.')
  if j<3:resident(j,x,y,'nmrm' if r==4 else 'hfoo',(['NZ15','tU11','NZ17'] if r==4 else ['tU13','tU14','hfoo'])[j],locals0[j])
 save('Integer',30,11 if r==4 else 12)
 for key,msg in enumerate((['The fish warden counts the brood while messengers walk between clans.','The fish farmers secure the brood and the villages take down their landing planks.','The clans open the smoked-fish store for the travelling company.'] if r==4 else ['Clerks exchange reports between the throne, academy and knights.','The guard clears the audience steps while the chancery impounds the supply registers.','The imperial academy issues protective field wards to the company.']),32):save('Str',key,q(msg))
 for i,v in register.items():
  st,msg=v[1 if r==4 else 0];save('Integer',100+i,st);save('Str',200+i,q(msg))
  save('Str',400+i,q(writs[i][1 if r==4 else 0]))
 for j,(name,dx,dy,d) in enumerate(tours[r]):
  save('Str',300+j,q(name));save('Real',310+j,f'{cx+dx}.');save('Real',320+j,f'{cy+dy}.');save('Real',330+j,f'{d}.')
 dx,dy=post[r];a.append(f"set u=CreateUnit(Player(PLAYER_NEUTRAL_PASSIVE),'vS18',{cx+dx-120}.,{cy+dy+115}.,270.)");save('UnitHandle',4,'u')
 a.append('set u=null')
 return fn('StreetSeed'+str(r),'\n'.join(a))
def satellite(path,k,anchors):
 dx,dy,role,skin=sat[k];b=-23410-k;a=['local unit u']
 def save(ty,key,v):a.append(f'call Save{ty}(udg_NzLedger,{b},{key},{v})')
 for j,(ox,oy) in enumerate([(40,-95),(-115,92),(173,-62),(-60,-235)]):
  x,y=anchors[j];save('Real',10+j,f'{x}.');save('Real',14+j,f'{y}.')
  if j<2:
   a.extend([f"set u=CreateUnit(Player(PLAYER_NEUTRAL_PASSIVE),'nmrm',{x}.,{y}.,230.)",f"call BlzSetUnitSkin(u,'{skin if j==0 else 'tU11'}')",f'call BlzSetUnitName(u,{q(clans[k+1]+" "+(role if j==0 else "reed runner"))})','call SetUnitInvulnerable(u,true)','call SetUnitAcquireRange(u,0.)','call SetUnitMoveSpeed(u,310.)'])
   a.extend(['call SetUnitCreepGuard(u,false)','call RemoveGuardPosition(u)'])
   save('UnitHandle',j,'u')
 for i,v in register.items():
  st,msg=v[k+2];save('Integer',100+i,st);save('Str',200+i,q(msg))
 save('Str',52,q(clans[k+1]));save('Str',53,q(['Healers carry the medicine baskets behind the shrine screens.','The veterans take the challenge bank and close the ring to outsiders.','Boat crews pull the gangplanks and move the stores offshore.','Hunters bring the families inside and shutter the smokehouse.'][k]))
 return fn('LakeVillage'+str(k),'\n'.join(a)+'\nset u=null')
def integrate(s,path):
 def edit(a,b,n=1):
  nonlocal s
  assert s.count(a)==n,(a,s.count(a));s=s.replace(a,b)
 code=r'''function LakeNews takes integer i, boolean levy, boolean announce returns nothing
    local integer k=0
    local integer b
    local integer stance
    local integer j
    local integer target
    local unit u
    local string msg
    loop
        exitwhen k==4
        set b=-23410-k
        set stance=LoadInteger(udg_NzLedger,b,100+i)
        set msg=LoadStr(udg_NzLedger,b,200+i)
        if i==0 then
            set stance=0
        elseif levy then
            set msg=LoadStr(udg_NzLedger,b,53)+" "+LoadStr(udg_NzLedger,-23104,400+i)
            set stance=3
        elseif stance==1 and (LoadInteger(udg_NzLedger,-23104,25)<0 or LoadBoolean(udg_NzLedger,-23104,60)) then
            set stance=2
            set msg=msg+" A council witness attends after the levy report."
        endif
        call SaveInteger(udg_NzLedger,b,21,stance)
        call SaveInteger(udg_NzLedger,b,22,i)
        if i>0 then
            call SaveStr(udg_NzLedger,b,23,msg)
            if announce then
                call NzSay(LoadStr(udg_NzLedger,b,52)+" | "+msg)
            endif
        endif
        set j=0
        loop
            exitwhen j==2
            set target=ModuloInteger(LoadInteger(udg_NzLedger,-23104,29)+j,4)
            if stance==1 then
                set target=j
            elseif stance==2 then
                set target=j+1
            elseif stance==3 then
                set target=3-j
                if levy and LoadInteger(udg_NzLedger,b,100+i)==1 and j==0 then
                    set target=1
                endif
            endif
            set u=LoadUnitHandle(udg_NzLedger,b,j)
            call SaveInteger(udg_NzLedger,b,40+j,target)
            call FootwayWalk(310+k,j)
            set j=j+1
        endloop
        set k=k+1
    endloop
    set u=null
endfunction
function LakeReport takes nothing returns nothing
    local integer k=0
    local integer b
    loop
        exitwhen k==4
        set b=-23410-k
        if HaveSavedString(udg_NzLedger,b,23) then
            call NzSay(LoadStr(udg_NzLedger,b,52)+" | "+LoadStr(udg_NzLedger,b,23))
        endif
        set k=k+1
    endloop
endfunction
'''
 import footways
 graphs={r:footways.model(path,r,points[r]) for r in (4,5)}
 for k,(dx,dy,*_) in enumerate(sat):
  graphs[310+k]=footways.model(path,4,[(dx+x,dy+y) for x,y in [(40,-95),(-115,92),(173,-62),(-60,-235)]])
 (work/'footways.json').write_text(json.dumps(graphs))
 edit('function StreetCity takes',''.join(seed(path,r,graphs[r]['anchors'])+footways.seedcode(r,graphs[r]) for r in (4,5))+''.join(satellite(path,k,graphs[310+k]['anchors'])+footways.seedcode(310+k,graphs[310+k]) for k in range(4))+footways.runtime+code+'function StreetCity takes')
 direct='        call DCOrderMove(u,LoadReal(udg_NzLedger,b,10+stop)+I2R(j-1)*34.,LoadReal(udg_NzLedger,b,14+stop)+I2R(j)*22.)'
 edit(direct,'        if r==4 or r==5 then\n            call FootwayWalk(r,j)\n        else\n    '+direct+'\n        endif')
 edit('    return r==0 or r==1 or r==6\n','    return r==0 or r==1 or r==4 or r==5 or r==6\n')
 edit('    call StreetTraffic(r,stance)','    call StreetTraffic(r,stance)\n    if r==4 then\n        call LakeNews(i,levy,false)\n    endif')
 edit('        set line=NzName(i)+" presents a levy writ. "+LoadStr(udg_NzLedger,b,33)','''        if r==4 or r==5 then
            set line=LoadStr(udg_NzLedger,b,400+i)+" "+LoadStr(udg_NzLedger,b,33)
        else
            set line=NzName(i)+" presents a levy writ. "+LoadStr(udg_NzLedger,b,33)
        endif''')
 edit('    call NzSay(NzRegionName(r)+" | "+LoadStr(udg_NzLedger,b,300+part)+". Type -leavewatch to return early.")','''    call NzSay(NzRegionName(r)+" | "+LoadStr(udg_NzLedger,b,300+part)+". Type -leavewatch to return early.")
    if r==4 and part!=3 and part>0 and LoadInteger(udg_NzLedger,b,22)>0 then
        call NzSay(LoadStr(udg_NzLedger,-23410-IntegerTertiaryOp(part>3,part-2,part-1),23))
    elseif (r==4 or r==5) and LoadInteger(udg_NzLedger,b,22)>0 then
        call NzSay(LoadStr(udg_NzLedger,b,23))
    endif''')
 edit('        call StreetTraffic(r,0)\n    endif\nendfunction','        call StreetTraffic(r,0)\n        if r==4 then\n            call LakeNews(0,false,false)\n        endif\n    endif\nendfunction')
 edit('exitwhen n>=3\n        set r=IntegerTertiaryOp(n==2,6,n)','exitwhen n>=5\n        set r=IntegerTertiaryOp(n>=2,n+2,n)')
 edit('            call StreetTraffic(r,0)\n        endif','            call StreetTraffic(r,0)\n            if r==4 then\n                call LakeNews(0,false,false)\n            endif\n        endif')
 edit('    if HaveSavedString(udg_NzLedger,b,61) then','    if r==4 then\n        call LakeReport()\n    endif\n    if HaveSavedString(udg_NzLedger,b,61) then')
 edit('    if r==6 then\n        call StreetCourier', '    if r==4 or r==5 then\n        call StreetCourier(r,9-r,levy)\n    elseif r==6 then\n        call StreetCourier')
 edit('        if origin==6 then\n            set news=', '''        if origin==4 then
            set news="The reed speakers send a fish consignment to the imperial quartermaster."
        elseif origin==5 then
            set news="The imperial chancery seals a supply warrant for the lake landing."
        elseif origin==6 then
            set news=''')
 edit('                    if r==0 then\n                        call SetWidgetLife','''                    if r==4 then
                        call SetWidgetLife(u,GetWidgetLife(u)+.18*BlzGetUnitMaxHP(u))
                        call SetUnitState(u,UNIT_STATE_MANA,GetUnitState(u,UNIT_STATE_MANA)+.12*GetUnitState(u,UNIT_STATE_MAX_MANA))
                    elseif r==5 then
                        if LoadReal(udg_NzLedger,GetHandleId(u),8)<=NzClock() or LoadReal(udg_NzLedger,GetHandleId(u),9)<1800. then
                            call CompanyWard(u,1800.)
                        endif
                    elseif r==0 then
                        call SetWidgetLife''')
 edit('(n==1 or n==2 or n==7) and arg==I2S(n)','(n==1 or n==2 or n==5 or n==6 or n==7) and arg==I2S(n)',2)
 edit('DCArg(s,2)=="4") then\n            call StreetWatch','DCArg(s,2)=="4" or ((n==5 or n==6) and (DCArg(s,2)=="5" or DCArg(s,2)=="6"))) then\n            call StreetWatch')
 edit('Choose district 1, 2 or 7 and view 1 to 4.','Choose district 1, 2, 5, 6 or 7. The lake and empire also offer views 5 and 6.')
 edit('1 for Carne, 2 for E-Rantel, or 7 for the royal capital.','1 Carne, 2 E-Rantel, 5 lake tribes, 6 Baharuth, or 7 royal capital.')
 edit('        call NzButton(d,"Use public counter",7167)','''        if r==4 or r==5 then
            call NzButton(d,LoadStr(udg_NzLedger,-23100-r,304),7135)
            call NzButton(d,LoadStr(udg_NzLedger,-23100-r,305),7136)
        endif
        call NzButton(d,"Use public counter",7167)''')
 edit('    elseif action==7134 then','    elseif (action==7135 or action==7136) and (r==4 or r==5) then\n        call StreetWatch(r,action-7131)\n        return\n    elseif action==7134 then')
 edit('    call ExecuteFunc("StreetSeed6")','    call ExecuteFunc("StreetSeed6")\n'+'\n'.join('    call ExecuteFunc("'+k+'")' for k in ['StreetSeed4','StreetSeed5',*['LakeVillage'+str(i) for i in range(4)]]))
 edit('    call TimerStart(CreateTimer(),23.,true,function StreetRhythm)','    call TimerStart(CreateTimer(),23.,true,function StreetRhythm)\n    call CreateQuestBJ(bj_QUESTTYPE_OPT_DISCOVERED,"The lake tribes and Baharuth","Dispatch to district 5 for the five lake tribes or 6 for the empire. Use -streets 5 for each clan report. Use -watchtown DISTRICT VIEW, with 1 to 6, to visit. Aid opens fish stores or academy wards. A levy puts the other district on alert.","ReplaceableTextures\\\\CommandButtons\\\\BTNScroll.blp")')
 from wardrobe import code as clothes
 edit('function LakeNews takes',clothes()+'function LakeNews takes')
 edit('    call ExecuteFunc("LakeVillage3")','    call ExecuteFunc("LakeVillage3")\n    call ExecuteFunc("FootwaySeed4")\n    call ExecuteFunc("FootwaySeed5")\n    call ExecuteFunc("FootwaySeed310")\n    call ExecuteFunc("FootwaySeed311")\n    call ExecuteFunc("FootwaySeed312")\n    call ExecuteFunc("FootwaySeed313")\n    call TimerStart(CreateTimer(),2.0,false,function LCOutfit4)\n    call TimerStart(CreateTimer(),2.1,false,function LCOutfit5)\n    call TimerStart(CreateTimer(),.10,true,function FootwayPulse)')
 return s
