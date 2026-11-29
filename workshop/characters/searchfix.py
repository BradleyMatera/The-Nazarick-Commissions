from nativeforge import *
L=C/'sanctum';s=get('war3.w3mod:UI/FrameDef/UI/EscMenuTemplates.fdf'.replace('/','\\')).decode().replace('\r','');start=s.index('Frame "BACKDROP" "EscMenuEditBoxBackdropTemplate"');end=s.index('// --- TEXTAREA',start)
(L/'Register.fdf').write_text(s[start:end].replace('EscMenuEditBoxBackdropTemplate','VaultSearchBackdropTemplate').replace('EscMenuEditBoxBackdrop"','VaultSearchBackdrop"').replace('EscMenuEditBoxTemplate','VaultSearchBox'),encoding='ascii')
(L/'Register.toc').write_bytes(b'Sanctum\\Register.fdf\r\n')
p=C/'vault_compile.py';s=p.read_text().replace("'EDITBOX','EscMenuEditBoxTemplate'","'EDITBOX','VaultSearchBox'").replace("'call VaultLayout()'","'call BlzLoadTOCFile(\"Sanctum\\\\\\\\Register.toc\")','call VaultLayout()'").replace("a.suffix in ('.mdx','.blp')","a.suffix in ('.mdx','.blp','.toc','.fdf')");p.write_text(s)
p=C/'vault_ui.j';s=p.read_text().replace('call BlzTriggerRegisterFrameEvent(t,f,FRAMEEVENT_EDITBOX_ENTER)','call BlzTriggerRegisterFrameEvent(t,f,FRAMEEVENT_EDITBOX_TEXT_CHANGED)\n            call BlzTriggerRegisterFrameEvent(t,f,FRAMEEVENT_EDITBOX_ENTER)').replace('call BlzFrameSetText(VaultFrame(41),','call BlzFrameSetText(VaultFrame(19),"Batch x"+I2S(VaultGet(15)))\n    call BlzFrameSetText(VaultFrame(41),');p.write_text(s)
p=C/'vault_game.j';s=p.read_text().replace('and not LoadBoolean(udg_NzLedger,GetHandleId(u),-14500) then','and LoadInteger(udg_NzLedger,GetHandleId(u),-14507)!=1 and not IsUnitType(u,UNIT_TYPE_STRUCTURE) then');p.write_text(s)

