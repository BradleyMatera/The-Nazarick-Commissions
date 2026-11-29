from pathlib import Path
p=Path(__file__).parent/'build.py'
s=p.read_text()
anchor=" (out/'war3map.j').write_bytes(enc(s));compilej(out/'war3map.j')"
v=""" # Legacy color multipliers on the old Warcraft models darken the painted faces.
 start=s.index('call SaveUnitHandle(udg_NzLedger,-12000,1,u)')
 stop=s.index('call SaveUnitHandle(udg_NzLedger,-12000,28,u)',start)
 district=s[start:stop]
 district,count=re.subn(r'    call SetUnitVertexColor\\(u,\\d+,\\d+,\\d+,255\\)\\n','',district)
 assert count==8,count
 s=s[:start]+district+s[stop:]
"""
assert anchor in s;p.write_text(s.replace(anchor,v+anchor))

