from land_fs import *
from encounters_fs import register
from levies_fs import levies,actions
import footways
def q(s):return '"'+s.replace('’',"'").replace('“',"'").replace('”',"'").replace('"',"'")+'"'
def fn(n,body):return 'function '+n+' takes nothing returns nothing\n'+'\n'.join(body)+'\nendfunction\n'
roles=[('Refuge bread keeper','Goblin trail scout','sE17','sE25'),('Ridge drum keeper','Troll hide bearer','ntrt','ntrg'),('Root listener','Western hollow runner','nnmg','nnsw'),('Hospice sister','Pilgrims’ porter','wC14','wC06'),('Reserve summoner','Scripture rank leader','sE28','tU22'),('Archive custodian','Black-seal witness','hmpr','hcth')]
regular=['The cook marks safe trails with split hazel sticks.','The ridge drums call the next challenger.','A listener checks the roots for an answering knock.','The sister counts beds and changes dressings.','The reserve lays out its summoning circles.','A second witness checks the seal on each returned case.']
def integrate(s,path):
 footways.work=here;footways.out=out;footways.inputs=inp
 def change(old,new,n=1):
  nonlocal s
  assert s.count(old)==n,(old,s.count(old));s=s.replace(old,new)
 definitions=[];inits=[]
 for r in groups:
  cx,cy=centers[r];b=-23100-r
  def vals(ty,key,v):return f'call Save{ty}(udg_NzLedger,{b},{key},{v})'
  a=['local unit u',vals('Integer',30,8 if r==2 else 22)]
  for j,(n,dx,dy,dist) in enumerate(tours[r]):a.extend([vals('Str',300+j,q(n)),vals('Real',310+j,f'{cx+dx}.'),vals('Real',320+j,f'{cy+dy}.'),vals('Real',330+j,f'{dist}.')])
  for j,label in enumerate((['The goblins keep the Carne trail marked.','Families move supplies off the main trail.','The herbalist opens the dressing baskets.'] if r==2 else ['The outer watch checks pilgrims at the steps.','Patient and archive doors close while the reserve musters.','The hospice issues blessed restoratives.']),32):a.append(vals('Str',j,q(label)))
  post=re.search(rf"set post=CreateUnit\([^\n]+NzRegionX\({r}\)\+\(([-\d.]+)\),NzRegionY\({r}\)\+\(([-\d.]+)\)",s);x=round(cx+float(post[1])-96);y=round(cy+float(post[2])+124)
  a+= [f"set u=CreateUnit(Player(PLAYER_NEUTRAL_PASSIVE),'vS18',{x}.,{y}.,270.)",vals('UnitHandle',4,'u'),'set u=null']
  for i,row in register.items():
   slot=0 if r==2 else 3;st,msg=row[slot];a.extend([vals('Integer',100+i,st),vals('Str',200+i,q(msg)),vals('Str',400+i,q(levies[i][r==8]))])
  definitions.append(fn('FSDistrict'+str(r),a));inits.append('FSDistrict'+str(r))
  for g,(dx,dy) in enumerate(places[r]):
   idx=(0 if r==2 else 3)+g;v=330+idx;b=-23100-v
   graph=footways.model(path,r,[(dx-140,dy-150),(dx+115,dy-110),(dx+195,dy+65),(dx-85,dy+135)])
   a=['local unit u',vals('Str',52,q(groups[r][g])),vals('Str',53,q(actions[idx])),vals('Str',54,q(regular[idx]))]
   for j,(x,y) in enumerate(graph['anchors']):
    a+= [vals('Real',10+j,f'{x}.'),vals('Real',14+j,f'{y}.')]
    if j<2:a+= [f"set u=CreateUnit(Player(PLAYER_NEUTRAL_PASSIVE),'{'hfoo' if r==8 else 'ogru'}',{x}.,{y}.,265.)",f"call BlzSetUnitSkin(u,'{roles[idx][2+j]}')",f'call BlzSetUnitName(u,{q(roles[idx][j])})','call SetUnitInvulnerable(u,true)','call SetUnitMoveSpeed(u,315.)','call SetUnitAcquireRange(u,0.)','call SetUnitCreepGuard(u,false)','call RemoveGuardPosition(u)',vals('UnitHandle',j,'u'),f'call SaveInteger(udg_NzLedger,GetHandleId(u),-23596,{v})',vals('Integer',40+j,j)]
   for i,row in register.items():
    st,msg=row[idx];a+= [vals('Integer',100+i,st),vals('Str',200+i,q(msg))]
   a+=['set u=null'];definitions.extend([fn('FSPost'+str(v),a),footways.seedcode(v,graph)]);inits+=['FSPost'+str(v),'FootwaySeed'+str(v)]
 code=r'''function FSNews takes integer r,integer officer,boolean levy returns nothing
    local integer idx=IntegerTertiaryOp(r==2,330,333)
    local integer end=idx+3
    local integer owner=-23100-r
    local integer b
    local integer j
    local integer stance
    local integer dest
    local string report
    loop
        exitwhen idx==end
        set b=-23100-idx
        set stance=LoadInteger(udg_NzLedger,b,100+officer)
        set report=LoadStr(udg_NzLedger,b,200+officer)
        if officer==0 then
            set stance=0
            set report=LoadStr(udg_NzLedger,b,54)
        elseif levy then
            set stance=3
            set report=LoadStr(udg_NzLedger,b,53)+" "+LoadStr(udg_NzLedger,owner,400+officer)
        elseif stance==1 and (LoadInteger(udg_NzLedger,owner,25)<0 or LoadBoolean(udg_NzLedger,owner,60)) then
            set stance=2
            set report=report+" A witness walks with the company after the levy."
        endif
        call SaveInteger(udg_NzLedger,b,21,stance)
        call SaveInteger(udg_NzLedger,b,22,officer)
        call SaveStr(udg_NzLedger,b,23,report)
        set j=0
        loop
            exitwhen j==2
            set dest=ModuloInteger(LoadInteger(udg_NzLedger,owner,29)+j,4)
            if stance==1 then
                set dest=j
            elseif stance==2 then
                set dest=j+1
            elseif stance==3 then
                set dest=3-j
            endif
            call SaveInteger(udg_NzLedger,b,40+j,dest)
            call FootwayWalk(idx,j)
            set j=j+1
        endloop
        set idx=idx+1
    endloop
endfunction
function FSSpeak takes integer idx returns nothing
    local integer b=-23100-idx
    local string report=LoadStr(udg_NzLedger,b,23)
    if report==null or report=="" then
        set report=LoadStr(udg_NzLedger,b,54)
    endif
    call NzSay(LoadStr(udg_NzLedger,b,52)+" | "+report)
endfunction
function FSSelected takes nothing returns nothing
    local integer idx=LoadInteger(udg_NzLedger,GetHandleId(GetTriggerUnit()),-23596)
    if idx>=330 and idx<=335 then
        call FSSpeak(idx)
    endif
endfunction
function FSListen takes nothing returns nothing
    local trigger t=CreateTrigger()
    call TriggerRegisterPlayerUnitEvent(t,Player(5),EVENT_PLAYER_UNIT_SELECTED,null)
    call TriggerAddAction(t,function FSSelected)
    set t=null
endfunction
'''
 # Preserve the existing commission actors, object types, owners and click handlers while fitting the old native buildings to these streets.
 for r,theme in [(2,['RefugeKitchen','StoneDrums','MossKnoll']),(8,['PilgrimHospice','GateChapel','VotiveTower'])]:
  name='FSOutfit'+str(r)
  a=['local group g=CreateGroup()','local unit u','local integer id',f'call GroupEnumUnitsInRange(g,NzRegionX({r}),NzRegionY({r}),2500.,null)','loop','set u=FirstOfGroup(g)','exitwhen u==null','call GroupRemoveUnit(g,u)','set id=GetUnitTypeId(u)','if BlzGetUnitSkin(u)==id and GetOwningPlayer(u)!=Player(5) then']
  lookup=[('hhou htow hkee hcas hbar hlum hbla otto ogre ostr owtw oalt orbr etol emow eaom eshy edob nfoh nmoo nfnp nfsp nfrt nefm nmer ngme ntav nmrk nvlk nmh0 nmh1',theme[0]),('harm halt hgra hvlt hshy hwtw hgtw hctw nfoa nfnt nfta ntt1 ntt2 ntt3 ntt4 nntg nmgv',theme[1]),('hars hhat hwtw nwad nwat eate hrat ndfl nfrm hvsh ujrd',theme[2])]
  used=set()
  for j,(ids,model) in enumerate(lookup):
   keys=[key for key in ids.split() if key not in used];used.update(keys)
   a+= [('if ' if j==0 else 'elseif ')+' or '.join("id=='"+key+"'" for key in keys)+' then',f"call BlzSetUnitSkin(u,'{raw(model)}')"]
  a+= ['endif','endif','endloop','call DestroyGroup(g)','call DestroyTimer(GetExpiredTimer())','set u=null','set g=null'];definitions.append(fn(name,a))
 change('function StreetCity takes',''.join(definitions)+code+'function StreetCity takes')
 change('return r==0 or r==1 or r==4 or r==5 or r==6','return r==0 or r==1 or r==2 or r==4 or r==5 or r==6 or r==8')
 change('    local unit u\n    loop\n        exitwhen j>=3\n        set u=LoadUnitHandle(udg_NzLedger,b,j)','    local unit u\n    if r==2 or r==8 then\n        call FSNews(r,LoadInteger(udg_NzLedger,b,22),LoadBoolean(udg_NzLedger,DCKey(r),3))\n        return\n    endif\n    loop\n        exitwhen j>=3\n        set u=LoadUnitHandle(udg_NzLedger,b,j)')
 change('        if r==4 or r==5 then\n            set line','        if r==2 or r==4 or r==5 or r==8 then\n            set line')
 change('        call StreetCourier(r,9-r,levy)','        call StreetCourier(r,9-r,levy)\n    elseif r==2 or r==8 then\n        call StreetCourier(r,IntegerTertiaryOp(r==2,0,1),levy)')
 change('        if origin==4 then','        if origin==2 then\n            set news="The forest runners bring relief bundles down the Carne trail."\n        elseif origin==8 then\n            set news="Pilgrim porters carry a sealed hospice consignment to E-Rantel."\n        elseif origin==4 then')
 change('    if r==4 then\n        call LakeReport()', '    if r==2 or r==8 then\n        call FSSpeak(IntegerTertiaryOp(r==2,330,333))\n        call FSSpeak(IntegerTertiaryOp(r==2,331,334))\n        call FSSpeak(IntegerTertiaryOp(r==2,332,335))\n    elseif r==4 then\n        call LakeReport()')
 change('    if r==4 and part!=3', '    if (r==2 or r==8) and part<3 then\n        call FSSpeak(IntegerTertiaryOp(r==2,330,333)+part)\n    elseif r==4 and part!=3')
 change('                    if r==4 then\n                        call SetWidgetLife', '''                    if r==2 then
                        call SetWidgetLife(u,GetWidgetLife(u)+.22*BlzGetUnitMaxHP(u))
                    elseif r==8 then
                        call SetWidgetLife(u,GetWidgetLife(u)+.12*BlzGetUnitMaxHP(u))
                        call SetUnitState(u,UNIT_STATE_MANA,GetUnitState(u,UNIT_STATE_MANA)+.20*GetUnitState(u,UNIT_STATE_MAX_MANA))
                    elseif r==4 then
                        call SetWidgetLife''')
 change('exitwhen n>=5\n        set r=IntegerTertiaryOp(n>=2,n+2,n)','exitwhen n>=7\n        set r=IntegerTertiaryOp(n>=5,IntegerTertiaryOp(n==5,2,8),IntegerTertiaryOp(n>=2,n+2,n))')
 change('        if r==4 or r==5 then\n            call NzButton','        if r==2 or r==4 or r==5 or r==8 then\n            call NzButton')
 change('(action==7135 or action==7136) and (r==4 or r==5)','(action==7135 or action==7136) and (r==2 or r==4 or r==5 or r==8)')
 change('(n==1 or n==2 or n==5 or n==6 or n==7)','StreetCity(n-1)',2);change('((n==5 or n==6) and','((n==3 or n==5 or n==6 or n==9) and')
 change('Choose district 1, 2, 5, 6 or 7. The lake and empire also offer views 5 and 6.','Choose district 1, 2, 3, 5, 6, 7 or 9. Tob, the lake, Baharuth and Slane have six views.')
 change('1 Carne, 2 E-Rantel, 5 lake tribes, 6 Baharuth, or 7 royal capital.','1 Carne, 2 E-Rantel, 3 Tob, 5 lake tribes, 6 Baharuth, 7 royal capital, or 9 Slane.')
 change('            call FootwayWalk(313,j)','            call FootwayWalk(313,j)\n'+'\n'.join(f'            call FootwayWalk({i},j)' for i in range(330,336)))
 change('    call ExecuteFunc("StreetSeed6")','    call ExecuteFunc("StreetSeed6")\n'+'\n'.join('    call ExecuteFunc("'+k+'")' for k in inits+['FSListen'])+'\n    call TimerStart(CreateTimer(),2.15,false,function FSOutfit2)\n    call TimerStart(CreateTimer(),2.25,false,function FSOutfit8)\n    call CreateQuestBJ(bj_QUESTTYPE_OPT_DISCOVERED,"Tob and the Slane border","Send an officer to district 3 or 9 with aid or a levy. Select a local speaker, or type -streets 3 or -streets 9 for all three reports. Use -watchtown DISTRICT VIEW for views 1 to 6. Completed aid unlocks provisions at the office.","ReplaceableTextures\\\\CommandButtons\\\\BTNScroll.blp")')
 return s

