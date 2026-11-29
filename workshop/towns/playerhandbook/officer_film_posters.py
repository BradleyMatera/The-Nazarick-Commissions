"""Give each guide player a real cast frame before the player presses Play."""
from encode_officer_films import stage, meta
from film_review import Image
from pathlib import Path
import json, subprocess

# Slots from the first set; choose a legible pose at ordinary playback size.
SLOTS=[2,2,0,2,2,0,1,3,0,3,1,2,1,0,1,0,1,2,0,2,2,1,2,1,0,1,3,1,2,1,3,0,0,2,2,2,3,1,0,1,0,2,1,0]
def run():
    manifest=json.loads(meta.read_text(encoding='utf8'))
    for a,n in enumerate(SLOTS,1):
        film=manifest[str(a)]
        video=stage/film['file'];out=video.with_suffix('.jpg')
        time=film['chapters'][n+1][0]+.72
        subprocess.run(['ffmpeg','-v','error','-y','-ss',str(time),'-i',str(video),'-frames:v','1','-q:v','3',str(out)],check=True)
        with Image.open(out) as im:
            im.load();assert im.size==(640,432),out
    print('Verified 44 officer posters from their actual skill chapters.')
if __name__=='__main__':run()
