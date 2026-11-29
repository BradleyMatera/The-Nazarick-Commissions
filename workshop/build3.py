from courtlib import *
from regions3 import *
import frontier3,runtime3,roster3,io,province3,policy3,grimoire3,fx3,landmarks3
title='Overlord - The New World'
def build():
 roster3.objects();grimoire3.objects();fx3.update();landmarks3.objects()
 js=Path('court/world.j').read_bytes().decode().replace('\r','')
 s=runtime3.apply(policy3.apply(province3.apply(frontier3.apply(js)))).replace('unit c, integer group returns','unit c, integer section returns').replace('i=group*5','i=section*5').replace('5+5*group','5+5*section').replace('1021-group','1021-section')
 s=fx3.apply(grimoire3.apply(s))
 # Put a distinct local interaction on selecting a resident, reusing the same geographic checks as direct chat.
 npc=jf('WorldAudience','nothing','local unit u=GetTriggerUnit()\nif LoadInteger(udg_NzLedger,GetHandleId(u),588)>0 and IsUnitInRange(gg_unit_U000_0163,u,1450.) then\n    call WorldCouncil(0)\nendif\nset u=null')
 s=s.replace('function NzFocus takes',npc+'function NzFocus takes')
 s=s.replace('call NzSeedWorld()','''set cast=CreateTrigger()
    call TriggerRegisterPlayerUnitEvent(cast,Player(5),EVENT_PLAYER_UNIT_SELECTED,null)
    call TriggerAddAction(cast,function WorldAudience)
    call CreateQuestBJ(bj_QUESTTYPE_OPT_DISCOVERED,"Roads, councils and supply","-atlas opens fifteen destinations. At a square, select a resident or type -talk. Collect an export and deliver it where it is needed, fund local research with five stores, or earn a welcoming council and negotiate a charter. Mobilization closes roads. -world shows local stores and research.","ReplaceableTextures\\\\CommandButtons\\\\BTNAz32.blp")
    call CreateQuestBJ(bj_QUESTTYPE_OPT_DISCOVERED,"Companion folios","Select any named companion and press B. Six pages cover personal arts, role techniques and field work. Four more pages change reach, strength and recovery. Related preparations share a cooldown. Full details are in The New World Field Guide.","ReplaceableTextures\\\\CommandButtons\\\\BTNAzBK.blp")
    call NzSeedWorld()''')
 s=landmarks3.apply(s)
 emit('war3map.j',enc(s))
 c=s[s.index('function NzSay '):s.index('function InitCustomTriggers ')].strip()
 wct=source('war3map.wct');off=wct.index(b'function NzSay');assert int.from_bytes(wct[off-4:off],'little')==len(wct)-off
 data=enc(c)+b'\0';emit('war3map.wct',wct[:off-4]+i(len(data))+data)
 wts=source('war3map.wts').decode('utf-8-sig').replace('\r','').replace('Overlord - Sovereign of Nazarick',title)
 def st(k,v):
  nonlocal wts
  wts,n=re.subn(r'(?ms)(^STRING '+str(k)+r'\n(?:^//[^\n]*\n)*\{\n).*?(\n\})',lambda m:m[1]+v+m[2],wts,count=1);assert n,k
 st(19,'Enter a pre-conquest New World as Ainz. Explore fifteen settlements, prepare your court, shape trade, and influence independent powers. Choose orange.');st(58,'The kingdom still holds E-Rantel. Imperial merchants cross the Katze Plains and the Great Lake tribes guard their shores. Play orange for Nazarick. F9 lists commands. Original map by King Fitjo.')
 emit('war3map.wts',b'\xef\xbb\xbf'+enc(wts))
 # Same geographical preview in the lobby and editor. In-game terrain minimap also prints distinct town dots.
 img=Image.open('court/terrain.png').convert('RGB').resize((256,256),Image.Resampling.LANCZOS);d=ImageDraw.Draw(img)
 for idx,(_,x,y,*_) in enumerate(sites):
  px=round((x+28672)*255/57344);py=round((28672-y)*255/57344);rad=3 if idx in (5,6,7) else 2
  d.ellipse((px-rad,py-rad,px+rad,py+rad),fill='#c6a261' if idx!=7 else '#b695e3',outline='#282d31')
 emit('war3mapMap.blp',blp(img));buf=io.BytesIO();img.save(buf,format='TGA');emit('war3mapPreview.tga',buf.getvalue());emit('war3mapImported\\war3mapPreview.tga',buf.getvalue())
 orig=source('war3map.imp');entries={str(f.relative_to(out)) for f in out.rglob('*') if f.is_file() and len(f.relative_to(out).parts)>1 and f.relative_to(out).parts[0]!='war3mapImported'};assert all(n.encode()+b'\0' not in orig for n in entries)
 emit('war3map.imp',orig[:4]+i(int.from_bytes(orig[4:8],'little')+len(entries))+orig[8:]+b''.join(b'\r'+z(n) for n in sorted(entries)))
 exe=r'F:\Games\Battle.net\Warcraft III\_retail_\x86_64\JassHelper\pjass.exe'
 subprocess.run([exe,'clean-common.j','clean-Blizzard.j',str(out/'war3map.j')],check=True)
 m=root/'NewWorld.w3x';shutil.copyfile(root/'Sovereign.w3x',m);h=opened(m,False);assert fn('SFileSetMaxFileCount',c_void_p,c_uint)(h,4096)
 for p in out.rglob('*'):
  if p.is_file():assert add(h,str(p),str(p.relative_to(out)).encode(),0x80000200,2,2),p
 assert cl(h);b=bytearray(m.read_bytes());end=b.index(0,8)+1;new=z(title)+b[end:end+8];b[8:512]=new+bytes(504-len(new));m.write_bytes(b)
 h=opened(m);dump=root/'court/verified';files=set((base/'files').read_text().splitlines())|{str(f.relative_to(out)) for f in out.rglob('*') if f.is_file()}
 for n in files:
  p=out/n if (out/n).exists() else base/n;assert extract(h,n.encode(),str(dump),0) and dump.read_bytes()==p.read_bytes(),n
 cl(h);print('verified',len(files),'entries;',m.stat().st_size,'bytes')
if __name__=='__main__':build()






