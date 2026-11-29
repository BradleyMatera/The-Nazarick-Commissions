from depthdata import *
import depthland,depthplay,depthcenter,depthtrim
title='Overlord - Depths of Nazarick'
def build():
 depthland.build();depthcenter.fix();depthtrim.fix();depthplay.objects()
 s=depthplay.apply(read('war3map.j').decode().replace('\r',''))
 # Add the ring to the original attendant's menu, preserving both interactions.
 s=s.replace("    elseif GetUnitTypeId(u)=='LN11' and IsUnitInRange(gg_unit_U000_0163,u,1200.) then\n        call DepthMenu(0)\n",'')
 s=s.replace('call NzButton(d,"Speak with the attendant",1100+i)','call NzButton(d,"Speak with the attendant",1100+i)\n        if i==11 then\n            call NzButton(d,"Enter the tomb",2411)\n        endif')
 s=s.replace('call NzButton(d,"Travel atlas",4)','call NzButton(d,"Travel atlas",4)\n        call NzButton(d,"Ring of Nazarick",2411)')
 s=s.replace('set c=null\nendfunction\n\nfunction NzWarriorEnd','set c=null\nendfunction\n\nfunction NzWarriorEnd')
 # Per-floor attendants walk between two stations. They share the local interaction with their service landmark.
 staff=['uaco','nmpe','nvlw','nvlw','uaco','nvil','nvlw','nvil']
 lines=[]
 for j in range(8):
  for k in range(2):
   lines.append(f"set u=CreateUnit(Player(PLAYER_NEUTRAL_PASSIVE),'{staff[j]}',{cx(j)-530+k*1020}.,29820.,90.)\ncall SaveInteger(udg_NzLedger,GetHandleId(u),1678,{j+1})\ncall SaveUnitHandle(udg_NzLedger,-7302,{2*j+k},u)")
 shift=jf('DepthShift','nothing','''local integer i=0
local real sign=1.
local unit u
if LoadBoolean(udg_NzLedger,-7300,15) then
    set sign=-1.
endif
call SaveBoolean(udg_NzLedger,-7300,15,sign>0.)
loop
    exitwhen i>=16
    set u=LoadUnitHandle(udg_NzLedger,-7302,i)
    if GetWidgetLife(u)>.405 then
        call IssuePointOrder(u,"move",DepthX(i/2)+sign*(400.+ModuloInteger(i,2)*650.),29770.+ModuloInteger(i,2)*320.)
    endif
    set i=i+1
endloop
set u=null''')
 s=s.replace('function DepthSeed takes',shift+'function DepthSeed takes').replace('call TimerStart(CreateTimer(),.5,true,function DepthPulse)','\n    '.join(lines)+'\n    call TimerStart(CreateTimer(),14.,true,function DepthShift)\n    call TimerStart(CreateTimer(),.5,true,function DepthPulse)')
 # Only select attendants on their own floor. Farther out, the floor menu remains available through chat.
 assert 'Enter the tomb' in s
 s=depthcenter.script(s)
 write('war3map.j',enc(s));c=s[s.index('function NzSay '):s.index('function InitCustomTriggers ')].strip();wct=read('war3map.wct');off=wct.index(b'function NzSay');data=enc(c)+b'\0';write('war3map.wct',wct[:off-4]+i(len(data))+data)
 wts=read('war3map.wts').decode('utf-8-sig').replace('Overlord - The New World',title)
 wts=wts.replace('Enter a pre-conquest New World as Ainz.','Enter the Great Tomb with -tomb. Eight interiors, household commissions and optional arena trials await. Explore a pre-conquest New World as Ainz.')
 write('war3map.wts',b'\xef\xbb\xbf'+enc(wts))
 orig=read('war3map.imp');assets=[str(f.relative_to(work)) for f in sorted(work.rglob('*')) if f.is_file() and len(f.relative_to(work).parts)>1 and f.relative_to(work).parts[0]!='war3mapImported']
 assert all(n.encode()+b'\0' not in orig for n in assets)
 write('war3map.imp',orig[:4]+i(int.from_bytes(orig[4:8],'little')+len(assets))+orig[8:]+b''.join(b'\r'+z(n) for n in assets))
 compilej(work/'war3map.j')
 m=depth/'Depths.w3x';shutil.copyfile(previous,m);h=opened(m,False)
 for p in work.rglob('*'):
  if p.is_file():assert add(h,str(p),str(p.relative_to(work)).encode(),0x80000200,2,2),p
 assert cl(h);b=bytearray(m.read_bytes());end=b.index(0,8)+1;hdr=z(title)+b[end:end+8];b[8:512]=hdr+bytes(504-len(hdr));m.write_bytes(b)
 h=opened(m);ls=depth/'list.txt';assert extract(h,b'(listfile)',str(ls),0);files=ls.read_text().splitlines();temp=depth/'readback'
 for n in files:
  assert extract(h,n.encode(),str(temp),0),n
  exp=(work/n).read_bytes() if (work/n).is_file() else read(n);assert temp.read_bytes()==exp,n
 assert cl(h)
 print('Archive entries',len(files),'MDX',sum(n.lower().endswith('.mdx') for n in files),'BLP',sum(n.lower().endswith('.blp') for n in files),'bytes',m.stat().st_size)
def compilej(p):
 subprocess.run([r'F:\Games\Battle.net\Warcraft III\_retail_\x86_64\JassHelper\pjass.exe','clean-common.j','clean-Blizzard.j',str(p)],check=True)
if __name__=='__main__':build()



