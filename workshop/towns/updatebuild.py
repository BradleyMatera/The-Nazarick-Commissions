from pathlib import Path
d=Path(__file__).parent
p=d/'build.py';s=p.read_text().replace(" save('war3map.w3u',pack(units))"," from native import buildings\n buildings(units)\n save('war3map.w3u',pack(units))")
s=s.replace(" objects();jass()"," from landscape import build as terrain\n terrain();objects();jass()")
idx=" old=s[s.index('    call CreateUnit(p,hall"
s=s.replace(idx,""" s=s.replace('function CreateNeutralPassive takes',(D/'block.j').read_text()+'function CreateNeutralPassive takes')
 start=s.index('function CreateNeutralPassive takes');at=s.index('endfunction',start)
 s=s[:at]+(D/'blockcalls.j').read_text()+s[at:]
 s=s.replace('        call DialogSetMessage(d,"Nazarick command")','        call DialogSetMessage(d,"Nazarick command")\\\\n        call NzButton(d,"Commands and playable seasons",8000)'.replace('\\\\n','\\n'))
"""+idx)
p.write_text(s)

