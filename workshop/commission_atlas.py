from pathlib import Path
import base64,io,re,struct
from html import escape
from courtlib import Image

def atlas(directory,script,regions):
    data=(directory/'war3map.w3e').read_bytes()
    off=13
    for n in range(2):
        off+=4+4*struct.unpack_from('<I',data,off)[0]
    w,h,ox,oy=struct.unpack_from('<IIff',data,off)
    off+=16
    palette=[(144,116,80),(148,124,83),(130,122,78),(122,119,108),(116,140,81),(92,115,69),(166,142,118),(104,110,114),(140,149,136),(208,215,210),(172,201,201),(133,151,79),(117,97,79),(108,91,84),(179,157,110),(81,105,64)]
    out=Image.new('RGB',(w,h))
    pixels=out.load()
    last=[0]*w
    for y in range(h):
        left=0
        for x in range(w):
            pos=off+7*(y*w+x)
            height=struct.unpack_from('<H',data,pos)[0]&0x7fff
            flags=data[pos+4]
            tone=palette[flags&15]
            if flags&64:tone=(93,139,145)
            elif flags&128:tone=(79,86,71)
            dx=height-left if x else 0
            dy=height-last[x] if y else 0
            shade=max(-27,min(25,(dy-dx)*.18))
            pixels[x,h-1-y]=tuple(int(max(0,min(255,c+shade))) for c in tone)
            left=last[x]=height
    mem=io.BytesIO();out.save(mem,'PNG',optimize=True)
    encoded=base64.b64encode(mem.getvalue()).decode('ascii')
    def centers(axis):
        match=re.search('function NzRegion'+axis+r' takes.*?endfunction',script,re.S)
        return [float(v) for v in re.findall(r'return (-?\d+)\.',match[0])]
    cx,cy=centers('X'),centers('Y')
    locs=re.findall(r"set post=CreateUnit\(Player\(PLAYER_NEUTRAL_PASSIVE\),'nvil',NzRegionX\((\d+)\)\+\((-?\d+)\.\),NzRegionY\(\d+\)\+\((-?\d+)\.\),235\.\)",script)
    assert len(locs)==15
    markers=[]
    for ix,sx,sy in locs:
        i=int(ix); ident=i+1
        x=100*((cx[i]+int(sx)-ox)/128)/(w-1)
        y=100*(1-((cy[i]+int(sy)-oy)/128)/(h-1))
        name=escape(regions[i][0][0],quote=True)
        assert 0<x<100 and 0<y<100
        markers.append(f'<a class="pin" href="#region-{ident}" title="{name}" aria-label="District {ident}, {name}" onclick="document.getElementById(this.hash.slice(1)).open=true" style="left:{x:.2f}%;top:{y:.2f}%">{ident}</a>')
    return f'''<style>.atlas{{margin:1em auto;max-width:37rem}}.atlas-map{{position:relative;border:1px solid #8e8067;line-height:0}}.atlas-map img{{width:100%;height:auto}}.atlas .pin{{position:absolute;transform:translate(-50%,-50%);width:1.65rem;height:1.65rem;display:grid;place-items:center;border:2px solid #f3e8c5;border-radius:100%;background:#4c342b;color:white;text-decoration:none;font:bold .86rem/1 system-ui,sans-serif}}.atlas .pin:hover,.atlas .pin:focus{{background:#783528;outline:2px solid white;z-index:1}}.atlas figcaption{{margin-top:.45em;font-size:.9em}}@media(max-width:450px){{.atlas .pin{{width:1.3rem;height:1.3rem;font-size:.72rem}}}}</style><figure class="atlas"><div class="atlas-map"><img alt="Terrain of the playable Warcraft map, with north at the top" width="{w}" height="{h}" src="data:image/png;base64,{encoded}">{"".join(markers)}</div><figcaption>Select a numbered office to open its orders. The markers use the positions of the liaisons in this build.</figcaption></figure>'''

