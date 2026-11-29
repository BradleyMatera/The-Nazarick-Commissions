from depthdata import *
import io
def fix():
 d=(work/'war3map.doo').read_bytes();n=int.from_bytes(d[12:16],'little');old=int.from_bytes(read('war3map.doo')[12:16],'little')
 records=[d[16+50*j:66+50*j] for j in range(n) if j>=old or struct.unpack_from('<f',d,16+50*j+12)[0]<26500.]
 write('war3map.doo',d[:12]+i(len(records))+b''.join(records)+d[-8:])
 im=Image.new('RGB',(448,480),'#273231');im.paste(Image.open('court/terrain.png').resize((448,448)).crop((0,16,448,448)),(0,32))
 cols=['#50454e','#426d67','#a7cfdd','#60864e','#7d4539','#cfbd92','#744755','#ac945e'];d=ImageDraw.Draw(im)
 for j,col in enumerate(cols):
  d.rounded_rectangle((j*56+4,6,j*56+51,26),4,fill=col);d.line((j*56+10,18,j*56+45,18),fill='#ddbd7b',width=2)
 from regions3 import sites
 for j,(_,x,y,*_) in enumerate(sites):
  px=(x+28672)/128;py=(30720-y)/128;d.ellipse((px-2,py-2,px+2,py+2),fill='#e3c87e' if j!=7 else '#d9aceb',outline='#28342c')
 im.save(depth/'Terrain survey.png');mini=im.resize((256,256),Image.Resampling.LANCZOS);write('war3mapMap.blp',blp(mini));bf=io.BytesIO();mini.save(bf,format='TGA');write('war3mapPreview.tga',bf.getvalue());write('war3mapImported\\war3mapPreview.tga',bf.getvalue())

