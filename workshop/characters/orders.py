from build import *
chapters=[
 ('Ainz and his household',[('Select Ainz','-ainz'),('Open the grimoire','-book'),('Recall an officer','-summon'),('Raise a formation','-army'),('Muster available officers','-muster'),('Raise the Death Legion','-rise'),('Nazarick command menu','-nazarick')]),
 ('The three seasons',[('Choose an episode','-anime'),('Track the current objective','-objective'),('Continue the season','-next'),('Replay the previous episode','-replay'),('Choose a story reset','-resetanime')]),
 ('Cities and councils',[('Choose a city or neighborhood','-cities'),('Use the regional atlas','-atlas'),('Inspect local services','-sites'),('Speak to the local council','-talk'),('Check standing','-standing'),('View the world report','-world'),('Grant relief','-aid')]),
 ('Officer dispatch',[('Commission a guardian or maid','-dispatch'),('List assignments','-assignments'),('Decide regional matters','-councils'),('Form an escort','-escort'),('Stand the escort down','-standdown')]),
 ('Operations and the Tomb',[('Inspect the field posts','-posts'),('Start the local operation','-operation'),('Withdraw the field force','-withdraw'),('Open the Tomb directory','-tomb'),('Enter floor activities','-floor'),('Carry out floor work','-work'),('Return from a floor','-return'),('Inspect floor seals','-seals')]),
 ('Original household orders',[('Summon to the throne','-come'),('Send guardians to duty','-duty'),('Attack with the selected force','-go kill'),('Attack with all forces','-all go kill'),('Recruit the selected unit','-join us'),('Revive the original heroes','-respawn')]),
 ('Original faction alliances',[(act+' '+c,cmd+' '+c.lower()) for act,cmd in [('Ally with','-ally'),('Break alliance with','-unally')] for c in ['Blue','Red','Teal','Yellow']])]
def enhance(s):
 start='function NzChat takes nothing returns nothing\n    local string s=StringCase(GetEventPlayerChatString(),false)'
 assert start in s
 s=s.replace(start,'function NzRunCommand takes string s returns nothing')
 mark=s.index('endfunction',s.index('function NzRunCommand takes'))+len('endfunction')
 s=s[:mark]+'\n\n'+jf('NzChat','nothing','call NzRunCommand(StringCase(GetEventPlayerChatString(),false))')+s[mark:]
 legacy={}
 for tr,cmd in re.findall(r'TriggerRegisterPlayerChatEvent\(\s*(gg_trg_\w+),\s*Player\(5\),\s*"([^"]+)"',s):legacy.setdefault(cmd.lower(),[]).append(tr)
 act='local integer a=VaultGet(83)\nlocal dialog d=LoadDialogHandle(udg_NzLedger,0,30)\nif not VaultInside(gg_unit_U000_0163) then\n    return\nendif\ncall VaultClose()\ncall DialogClear(d)\ncall FlushChildHashtable(udg_NzLedger,7)\nif a==9400 then\n    call DialogSetMessage(d,"Field orders | Ainz executes orders at his entry beacon")\n'
 for k,(name,cmds) in enumerate(chapters):act+=f'    call NzButton(d,{q(name)},{9401+k})\n'
 for k,(name,cmds) in enumerate(chapters):
  act+=f'elseif a=={9401+k} then\n    call DialogSetMessage(d,{q(name)})\n'
  for j,(label,cmd) in enumerate(cmds):act+=f'    call NzButton(d,{q(label)},{9420+k*10+j})\n'
  act+='    call NzButton(d,"Field orders",9400)\n'
 act+='elseif a==9499 then\n    call VaultOpen(0)\n    return\nelse\n    call VaultReturn()\n'
 for k,(_,cmds) in enumerate(chapters):
  for j,(_,cmd) in enumerate(cmds):
   sig='    if' if k==0 and j==0 else '    elseif'
   act+=f'{sig} a=={9420+k*10+j} then\n'
   if k in [5,6]:assert cmd in legacy,cmd
   if cmd in legacy and k in [5,6]:act+=''.join(f'        call ConditionalTriggerExecute({tr})\n' for tr in legacy[cmd])
   else:act+=f'        call NzRunCommand({q(cmd)})\n'
 act+='    endif\n    return\nendif\ncall NzButton(d,"Summoning register",9499)\ncall DialogDisplay(Player(5),d,true)\nset d=null'
 s=s.replace('function NzArtPath takes',jf('VaultOrders','nothing',act)+'function NzArtPath takes')
 s=s.replace('    if a>=9300 and a<=9362 then','    if a>=9400 and a<=9499 then\n        call SaveInteger(udg_NzLedger,-14500,83,a)\n        call ExecuteFunc("VaultOrders")\n    elseif a>=9300 and a<=9362 then')
 s=s.replace('    elseif k==20 then','    elseif k==24 then\n        call VaultSet(83,9400)\n        call ExecuteFunc("VaultOrders")\n        return\n    elseif k==20 then')
 s=s.replace('    call VaultElement("BUTTON","ScriptDialogButton",60,','    call VaultElement("BUTTON","ScriptDialogButton",24,.504,.524,.105,.025,"Field orders")\n    call VaultElement("BUTTON","ScriptDialogButton",60,')
 s=s.replace('and LoadInteger(udg_NzLedger,GetHandleId(u),-14507)!=1 and not IsUnitType(u,UNIT_TYPE_STRUCTURE) then','and LoadInteger(udg_NzLedger,GetHandleId(u),-14507)!=1 then')
 return s

