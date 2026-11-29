from spell_artwork import *
from common import ImageFont
import textwrap
review=repo/'docs/art/spell-buttons.webp'
keys=[('Fireball','BTNArt18','BTNArt46'),('Hell Flame','BTNArt16','BTNArt47'),('Glacial Advance','BTNRv0D','BTNRv0D'),('Four Blades, One Opening','BTNRv0E','BTNRv0E')]
before=work/'first-run-patch/map.pending'
h=opened(before)
try:
    sheet=Image.new('RGB',(880,340),'#17181b');draw=ImageDraw.Draw(sheet)
    font=ImageFont.truetype('C:/Windows/Fonts/segoeui.ttf',18)
    bold=ImageFont.truetype('C:/Windows/Fonts/segoeuib.ttf',22)
    small=ImageFont.truetype('C:/Windows/Fonts/segoeui.ttf',16)
    draw.text((24,18),'Ainz and Cocytus',font=bold,fill='#f0e4c9')
    draw.text((24,53),'The same four commands, shown with their actual Warcraft button art.',font=small,fill='#c2c2bd')
    draw.text((24,106),'Earlier',font=font,fill='#b0b0ab');draw.text((24,216),'Updated',font=font,fill='#f1e0b2')
    for i,(label,old,new) in enumerate(keys):
        x=180+i*173
        archive='ReplaceableTextures/CommandButtons/'
        temp=audit/'old-preview.blp'
        assert extract(h,(archive+old+'.blp').replace('/','\\').encode(),str(temp),0)
        prev=read_blp(temp.read_bytes());now=read_blp((out/(archive+new+'.blp')).read_bytes())
        for y,img in [(85,prev),(186,now)]:sheet.paste(img.resize((84,84),Image.Resampling.LANCZOS),(x,y))
        for r,line in enumerate(textwrap.wrap(label,width=17)):draw.text((x,277+r*20),line,font=small,fill='#eeeeea')
    sheet.save(review,'WEBP',quality=94,method=6)
finally:cl(h)

