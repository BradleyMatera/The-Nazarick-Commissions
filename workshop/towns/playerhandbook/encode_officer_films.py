"""Turn observed Warcraft renders into seekable chapters in the existing field guide."""
from film_review import *
import subprocess,time
from PIL import Image,ImageDraw,ImageFont,ImageOps
stage=folder/'guide-media';stage.mkdir(exist_ok=True)
meta=stage/'chapters.json';W,H,FPS=640,432,10
titlefont=ImageFont.truetype('C:/Windows/Fonts/seguisb.ttf',19)
smallfont=ImageFont.truetype('C:/Windows/Fonts/segoeui.ttf',15)
def encode(a):
    final=stage/f'officer-{a:02}.mp4'
    if final.exists() and (stage/f'{a:02}.json').exists():return
    shots=[take/f'{a:02}-00-walk.webp']+[take/f'{a:02}-{n:02}-cast.webp' for n in range(48)]
    if not all(p.is_file() and p.stat().st_size for p in shots):return False
    p=stage/f'{a:02}.tmp.mp4'
    pipe=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pixel_format','rgb24','-s',f'{W}x{H}','-framerate',str(FPS),'-i','-','-an','-c:v','libx264','-threads','2','-preset','veryfast','-crf','23','-pix_fmt','yuv420p','-g','10','-movflags','+faststart',str(p)],stdin=subprocess.PIPE)
    frames=0;chapters=[]
    try:
        for n,file in enumerate(shots,-1):
            with Image.open(file) as im:
                im.load()
                count=im.n_frames
                k=f'{a:02}-{n:02}'
                label='Walking into position' if n<0 else index[k][1]
                caption='Movement' if n<0 else f'Skill set {n//4+1} of 12    /    {"QWER"[n%4]}'
                chapters.append([frames/FPS,label])
                length=18 if n<0 or n<4 or n>=44 else 13
                for j in range(length):
                    im.seek(min(count-1,int(j*count/length)))
                    view=ImageOps.contain(im.convert('RGB'),(W,H-52),Image.Resampling.LANCZOS)
                    out=Image.new('RGB',(W,H),'#101318')
                    out.paste(view,((W-view.width)//2,0))
                    draw=ImageDraw.Draw(out)
                    draw.text((12,H-51),label,font=titlefont,fill='#f2e6d0')
                    draw.text((13,H-25),names[a]+'    /    '+caption,font=smallfont,fill='#bec8cb')
                    pipe.stdin.write(out.tobytes());frames+=1
        pipe.stdin.close()
        if pipe.wait()!=0:raise RuntimeError(f'Video encoder failed for {a}')
    except BaseException:
        pipe.kill();pipe.wait();raise
    probe=json.loads(subprocess.check_output(['ffprobe','-v','error','-select_streams','v:0','-show_entries','stream=nb_frames,width,height,codec_name','-of','json',str(p)]))['streams'][0]
    assert int(probe['nb_frames'])==frames and probe['codec_name']=='h264' and probe['width']==W and probe['height']==H
    os.replace(p,final)
    data={'name':names[a],'file':final.name,'duration':frames/FPS,'chapters':chapters}
    (stage/f'{a:02}.json').write_text(json.dumps(data,ensure_ascii=False),encoding='utf8')
    print('Encoded',a,names[a],frames,'frames',flush=True)
    return True
if __name__=='__main__':
    streaming='--follow' in sys.argv
    pending=set(range(1,45))
    while pending:
        for a in sorted(pending):
            if encode(a) is not False:pending.remove(a)
        if not streaming:break
        if pending:time.sleep(3)
    rows={str(i):json.loads((stage/f'{i:02}.json').read_text(encoding='utf8')) for i in range(1,45) if (stage/f'{i:02}.json').exists()}
    if len(rows)==44:meta.write_text(json.dumps(rows,ensure_ascii=False,indent=1),encoding='utf8')
