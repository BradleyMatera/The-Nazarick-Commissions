from sanctum_data import *
from nativeforge import A,F
def packvault(dest,qa=False):
 book=produce()
 units=parse((L/'war3map.w3u').read_bytes())
 for idx,(key,mesh,name) in enumerate([('sP00','N000Base','Warcraft | Sorceress'),('sP01','N000','Albedo | wardrobe study'),('sP02','N001Base','Warcraft | Crypt Lord'),('sP03','N001','Cocytus | armor study')]):
  row=('hfoo',key,[]);units[1].append(row)
  for k,v in [('unam',name),('umdl','Forge\\'+mesh+'.mdx'),('uabi',''),('uico','Sanctum\\Reliquary.blp')]:patchrow(row,k,3,v)
  patchrow(row,'usca',1,1.12 if idx<2 else .97)
  book.append(dict(raw=key,name=name,group=1,note='Model workshop | native skeleton, four levels of detail',icon='Sanctum\\Reliquary.blp',city=0))
 for raw,mesh in [('sV01','WallRun'),('sV02','TombPylon'),('sV03','GardenLantern')]:
  row=('hhou',raw,[]);units[1].append(row)
  for key,v in [('unam','Sanctum masonry'),('umdl','Townscape\\\\'+mesh+'.mdx'),('uabi','Avul,Aloc'),('upat','')]:patchrow(row,key,3,v)
  patchrow(row,'ucol',1,0.);patchrow(row,'usca',1,1.17 if raw=='sV01' else .91)
 (L/'war3map.w3u').write_bytes(pack(units));(L/'catalog.json').write_text(json.dumps(book,ensure_ascii=False),encoding='utf8')
 # A dark enamel frame with stepped brass lips, unobtrusive engraving and grouped reading surfaces.
 im=Image.new('RGB',(1024,768));yy,xx=np.mgrid[:768,:1024];noise=np.random.default_rng(674).normal(0,1.7,xx.shape);fade=1-np.hypot((xx-290)/1250,(yy-120)/550).clip(0,1);clr=np.stack([18+15*fade+noise,24+14*fade+noise,34+17*fade+noise],2);im=Image.fromarray(np.uint8(clr.clip(0,255)));dr=ImageDraw.Draw(im)
 for edge,col in [(0,'#4c4033'),(3,'#aa9069'),(6,'#252d36'),(9,'#685d4c')]:dr.rectangle((edge,edge,1023-edge,767-edge),outline=col,width=2)
 for x,y in [(23,23),(1000,23),(23,744),(1000,744)]:dr.polygon([(x,y-7),(x+6,y),(x,y+7),(x-6,y)],fill='#b89b67')
 dr.line((46,118,975,118),fill='#675b47',width=2);dr.line((559,155,559,651),fill='#4d4d4b',width=2)
 (L/'Register.blp').write_bytes(blp(im.resize((1024,512))))
 def line(kind,template,k,x,y,w,h,label):return 'call VaultElement('+','.join([q(kind),q(template),str(k),*[f'{n:.4f}' for n in (x,y,w,h)],q(label)])+')'
 def button(k,x,y,w,h,label):return line('BUTTON','ScriptDialogButton',k,x,y,w,h,label)
 ui=[line('BACKDROP','',0,.125,.533,.55,.372,'Sanctum\\Register.blp'),
 line('TEXT','',40,.143,.519,.35,.023,'|cffe7c794SOVEREIGN SANCTUM|r     /     Summoning register'),
 button(23,.142,.491,.078,.030,'Search'),line('EDITBOX','VaultSearchBox',51,.224,.491,.225,.030,''),
 line('TEXT','',41,.146,.229,.19,.018,''),line('TEXT','',42,.432,.406,.217,.067,''),
 line('BACKDROP','',43,.435,.457,.04,.04,'Sanctum\\Reliquary.blp'),
 line('TEXT','',44,.143,.194,.5,.018,''),
 button(60,.677,.552,.080,.025,'Sanctum'),button(22,.615,.524,.047,.025,'Close'),
 button(11,.313,.234,.048,.024,'Prev'),button(12,.363,.234,.048,.024,'Next')]
 for k,label in enumerate(['All','Court','Cities','Legions']):ui.append(button(7+k,.141+.069*k,.457,.068,.024,label))
 for k in range(6):ui.append(button(k+1,.142,.425-.0315*k,.271,.029,''))
 ui+=[line('TEXT','',46,.436,.345,.21,.016,'Destination'),button(16,.432,.327,.219,.028,'Training floor'),button(17,.432,.293,.108,.027,'Allied'),button(19,.546,.293,.106,.027,'Batch size'),button(18,.432,.257,.219,.032,'Summon'),button(20,.43,.217,.11,.026,'Trial controls'),button(21,.543,.217,.11,.026,'Return')]
 uicode=jf('VaultLayout','nothing','\n'.join(ui))
 calls=[];seed=[]
 for j,v in enumerate(book+[dict(raw='sDum',name='Crucible target',group=3,city=0,note='Damage target',icon='Sanctum\\Crucible.blp')],1):
  bank=-14600-j
  seed.append("call VaultRegister("+','.join([str(bank),"'"+v['raw']+"'",q(v['name']),str(v['group']),str(v['city']),q(v['note']),q(v['icon'])])+')')
 for j in range(0,len(seed),35):
  fn='VaultNames'+str(j);uicode+=jf(fn,'nothing','\n'.join(seed[j:j+35]));calls.append('call ExecuteFunc("'+fn+'")')
 housepos=[(0,0),(-850,450),(0,700),(850,450),(840,-570),(-860,-570)]
 calls+=['call VaultSet(99,'+str(len(book))+')','call VaultSet(15,1)','call BlzLoadTOCFile("Sanctum\\\\Register.toc")','call VaultLayout()','call VaultClose()','call SaveStr(udg_NzLedger,-14500,31,"Choose a name, destination and allegiance.")']
 for j,(dx,dy) in enumerate(housepos):
  xy=f'{CX+dx}.,{CY+dy}.' if j else 'GetUnitX(gg_unit_U000_0163)+225.,GetUnitY(gg_unit_U000_0163)-185.'
  calls.append("set u=CreateUnit(Player(PLAYER_NEUTRAL_PASSIVE),'sH%02d',"%j+xy+",270.)\ncall SetUnitInvulnerable(u,true)\ncall SaveBoolean(udg_NzLedger,GetHandleId(u),-14500,true)\ncall SaveUnitHandle(udg_NzLedger,-14506,"+str(j)+",u)")
 for side in (-1,1):
  for j in range(-6,7):calls.append("call CreateUnit(Player(PLAYER_NEUTRAL_PASSIVE),'sV01',"+str(CX+j*250)+".,"+str(CY+side*1170)+".,0.)")
  for j in range(-4,5):calls.append("call CreateUnit(Player(PLAYER_NEUTRAL_PASSIVE),'sV01',"+str(CX+side*1660)+".,"+str(CY+j*245)+".,90.)")
  for j in (-1,0,1):calls.append("call CreateUnit(Player(PLAYER_NEUTRAL_PASSIVE),'sV02',"+str(CX+side*1620)+".,"+str(CY+j*1110)+".,270.)")
  for j in (-2,-1,1,2):calls.append("call CreateUnit(Player(PLAYER_NEUTRAL_PASSIVE),'sV03',"+str(CX+j*350)+".,"+str(CY+side*320)+".,270.)")
 calls+=['call TriggerRegisterPlayerUnitEvent(t,Player(5),EVENT_PLAYER_UNIT_SELECTED,null)','call TriggerAddAction(t,function VaultSelected)','set t=CreateTrigger()','call TriggerRegisterEnterRectSimple(t,Rect(-29212.,-28742.,-25572.,-26042.))','call TriggerAddAction(t,function VaultGateCheck)','set t=CreateTrigger()','call TriggerRegisterLeaveRectSimple(t,Rect(-29212.,-28742.,-25572.,-26042.))','call TriggerAddAction(t,function VaultBoundaryLeft)','set t=CreateTrigger()','call TriggerRegisterAnyUnitEventBJ(t,EVENT_PLAYER_UNIT_DAMAGED)','call TriggerAddAction(t,function VaultDamage)','set t=null','set u=null']
 register=jf('VaultRegister','integer b,integer raw,string name,integer groupid,integer city,string note,string icon','\n'.join([f'call Save{typ}(udg_NzLedger,b,{j},{var})' for j,(typ,var) in enumerate([('Integer','raw'),('Str','name'),('Integer','groupid'),('Integer','city'),('Str','note'),('Str','icon')])]))
 init=jf('VaultInit','nothing','local trigger t=CreateTrigger()\nlocal unit u\n'+'\n'.join(calls))
 vgame=(C/'vault_game.j').read_text().replace('            call UnitStripHeroLevel(u,0)\n','').replace('            call UnitSetUsesFood(u,false)\n','')
 block=vgame+'\n'+(C/'vault_ui.j').read_text()+'\n'+register+uicode+init
 s=(out/'war3map.j').read_text(encoding='utf8');s=s.replace('function NzChat takes',block+'\nfunction NzChat takes')
 s=s.replace('    if AtlasChat(s) then','    if s=="-lab" or s=="-sanctum" then\n        call VaultEnter()\n        call VaultOpen(0)\n        return\n    elseif s=="-lab exit" then\n        call VaultReturn()\n        return\n    elseif AtlasChat(s) then')
 s=s.replace('    if a>=8000 and a<=8999 then','    if a>=9300 and a<=9362 then\n        call SaveInteger(udg_NzLedger,-14500,83,a)\n        call ExecuteFunc("VaultMenuClick")\n    elseif a>=8000 and a<=8999 then')
 s=s.replace('        call NzButton(d,"Original map commands",8006)','        call NzButton(d,"Original map commands",8006)\n        call NzButton(d,"Enter the Sovereign Sanctum",9350)')
 s=s.replace('    call AtlasSeed()','    call AtlasSeed()\n    call TimerStart(CreateTimer(),1.75,false,function VaultInit)')
 s=s.replace('    if TownHostile(u) then','    if i>5000 then\n        return u!=null and GetWidgetLife(u)>.405 and IsUnitEnemy(u,GetOwningPlayer(c)) and not IsUnitType(u,UNIT_TYPE_STRUCTURE)\n    endif\n    if TownHostile(u) then',1)
 # Prevent the city replicas from sharing the real resident target and cooldown ledger. Choose a nearby counterpart for no-target skills.
 needle='    call TownResolve(id,slot,c,LoadUnitHandle(udg_NzLedger,b,25))'
 repl='''    if id>5000 then
        if LoadInteger(udg_NzLedger,b,2+slot)<=5 then
            call TownResolve(id,slot,c,VaultFoe(c))
        else
            call TownResolve(id,slot,c,c)
        endif
    else
    '''+needle+'''
    endif'''
 s=s.replace(needle,repl).replace('function TownCast takes',jf('VaultFoe','unit c','''local group g=CreateGroup()
local unit v
local unit best=null
local real dist=1401.
local real d
call GroupEnumUnitsInRange(g,GetUnitX(c),GetUnitY(c),1400.,null)
loop
    set v=FirstOfGroup(g)
    exitwhen v==null
    call GroupRemoveUnit(g,v)
    if TownThreat(c,v) then
        set d=SquareRoot((GetUnitX(c)-GetUnitX(v))*(GetUnitX(c)-GetUnitX(v))+(GetUnitY(c)-GetUnitY(v))*(GetUnitY(c)-GetUnitY(v)))
        if d<dist then
            set best=v
            set dist=d
        endif
    endif
endloop
call DestroyGroup(g)
set g=null
return best''','unit')+'function TownCast takes')
 from orders import enhance
 s=enhance(s);p=L/'war3map.j';p.write_bytes(enc(s));compilej(p)
 w=(out/'war3map.wct').read_bytes();idx=w.index(b'function NzSay ');custom=enc(s[s.index('function NzSay '):s.index('function InitCustomTriggers ')].strip())+b'\0';(L/'war3map.wct').write_bytes(w[:idx-4]+i(len(custom))+custom)
 files={k:L/k for k in ['war3map.j','war3map.wct','war3map.w3e','war3map.wpm','war3map.w3u','war3mapMap.blp']}
 files.update({'Sanctum\\'+a.name:a for a in L.iterdir() if a.suffix in ('.mdx','.blp','.toc','.fdf') and not a.name.startswith('war3map')})
 files.update({'Forge\\'+a.name:a for a in F.iterdir() if a.suffix=='.dds' or a.name in ('N000.mdx','N001.mdx','N000Base.mdx','N001Base.mdx')})
 imp=(out/'war3map.imp').read_bytes();new=[k for k in files if '\\' in k];(L/'war3map.imp').write_bytes(imp[:4]+i(u32local(imp,4)+len(new))+imp[8:]+b''.join(b'\r'+z(k) for k in new));files['war3map.imp']=L/'war3map.imp'
 shutil.copyfile(target,dest);h=opened(dest,False)
 try:
  for k,a in files.items():assert add(h,str(a),k.encode(),0x80000200,2,2),k
 finally:cl(h)
 print(len(book),'entries',len(files),'updated archive members',dest.stat().st_size)
def u32local(b,n):return struct.unpack_from('<I',b,n)[0]
if __name__=='__main__':packvault(L/'workspace.tmp')

