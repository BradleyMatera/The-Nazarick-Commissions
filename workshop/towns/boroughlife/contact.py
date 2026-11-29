from realm import *
def make():
    sheet=Image.new('RGB',(1100,10*114),'#263632');d=ImageDraw.Draw(sheet)
    for n in range(1,51):
        im=Image.open(root/'characters/WardCircuitB'/f'{n}_stand.png').convert('RGB')
        w,h=im.size;im=im.crop((w*.17,h*.14,w*.83,h*.71)).resize((214,91),Image.Resampling.LANCZOS)
        x=((n-1)%5)*220;y=((n-1)//5)*114;sheet.paste(im,(x,y));d.text((x+2,y+92),str(n)+' '+regions[n-1][0],fill='#f8ebba')
    sheet.save(work/'contact.jpg',quality=88)
if __name__=='__main__': make()
