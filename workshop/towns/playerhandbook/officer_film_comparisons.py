"""Make the two review comparisons from the unaltered Warcraft recordings."""
from film_frames import folder,Image,ImageOps,ImageDraw,samples
from PIL import ImageFont
def build():
    stage=folder/'guide-media'
    heading=ImageFont.truetype('C:/Windows/Fonts/seguisb.ttf',20)

    def make(a,name,labels,crop):
        earlier=folder/'full/takes'/f'{a:02}-00-cast.webp'
        new=next(folder/q/f'{a:02}-00-cast.webp' for q in ('takes','second/takes') if (folder/q/f'{a:02}-00-cast.webp').exists())
        sheet=Image.new('RGB',(756,448),'#10151b');d=ImageDraw.Draw(sheet)
        for i,(path,tag) in enumerate(zip((earlier,new),labels)):
            y=224*i;d.text((8,y+3),tag,font=heading,fill='#f1e6ce')
            with Image.open(path) as im:
                for j,fr in enumerate(samples(im,[.16,.48,.82])):
                    if crop:fr=fr.crop(crop)
                    sheet.paste(ImageOps.fit(fr,(249,187)),(j*252,y+32))
        sheet.save(stage/(name+'-comparison.jpg'),quality=91)
    make(9,'yuri',('Earlier gauntlet strike','Revised gauntlet strike'),(400,10,725,350))
    make(16,'gargantua',('Earlier camera','Wider guide camera'),None)
if __name__=='__main__':build()
