from company_paint import *
import shutil
atlasdir=Path.home()/'.codex/generated_images/01a22091-95fb-7662-911a-461b3a0648ba'
new=folder/'Court portrait materials.png'
if not new.exists():shutil.copyfile(next(atlasdir.glob('exec-641ef886*.png')),new)
fresh=Image.open(new).convert('RGB');old=Image.open(next(atlasdir.glob('exec-a31*.png'))).convert('RGB')
def cell(at,k,cols,rows):
 w,h=at.size;return at.crop((w*(k%cols)//cols+2,h*(k//cols)//rows+2,w*((k%cols)+1)//cols-2,h*((k//cols)+1)//rows-2))
special={-1:0,26:1,40:2,39:3,20:4,25:5,5:6,0:7}
for j in range(-1,len(kits)):
 raw='U000' if j<0 else kits[j]['raw']
 face=cell(fresh,special[j],4,2) if j in special else cell(old,j,8,6)
 face.resize((192,192),Image.Resampling.LANCZOS).save(folder/'portraits'/(raw+'.png'))
 if j>=0:write('Retinue/F'+raw+'.blp',blp(face.resize((128,128),Image.Resampling.LANCZOS)))
 im=face.resize((64,64),Image.Resampling.LANCZOS);ImageDraw.Draw(im).rectangle((0,0,63,63),outline='#b9a272',width=2);filename='ReplaceableTextures\\CommandButtons\\BTNCourt'+raw+'.blp';write(filename,blp(im));write(filename.replace('CommandButtons\\BTN','CommandButtonsDisabled\\DISBTN'),blp(ImageEnhance.Brightness(im).enhance(.34)))

