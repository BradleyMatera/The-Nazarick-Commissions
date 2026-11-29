from pathlib import Path
C=Path(__file__).parent
p=C/'models.cjs';s=p.read_text().replace("mat(m,'Cast\\'+row.raw+'Cloth.blp')","mat(m,'Cast\\\\'+row.raw+'Cloth.blp')");s=s.replace("m.Textures[0].Image='Cast\\\\'+row.raw+'.blp';m.Materials[0].Layers[0].Shading=17","m.Textures[0].Image='Cast\\\\'+row.raw+'Light.blp';m.Materials[0].Layers[0].Shading=17")
assert "+'Light.blp';m.Materials[0].Layers[0].Shading=17" in s
p.write_text(s)
p=C/'showcase.py';s=p.read_text().replace('        call SetUnitVertexColor(u,255,255,255,255)\n','').replace('        call SetUnitScale(u,1.,1.,1.)\n','')
s=s.replace('set slot=(tick-7)/2','set slot=(tick-7)/2').replace('tick>=7 and tick<=17 and ModuloInteger(tick,2)==1','tick>=7 and tick<=14').replace('set slot=(tick-7)/2','set slot=tick-7')
p.write_text(s)

