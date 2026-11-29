from pathlib import Path
import sys
D=Path(__file__).resolve().parent;root=D.parent;sys.path.insert(0,str(root))
from courtlib import opened,extract,cl,add,blp,Image,ImageDraw,ImageFont,np,parse,pack,patchrow,q,jf,i,z,enc
import struct,math,re,json,shutil,hashlib,subprocess
maps=Path.home()/'OneDrive/Documents/Warcraft III/Maps/Download'
active=maps/'Overlord - The Nazarick Commissions.w3x'
title=active.stem
guide=maps.parents[1]/title/'Commission Field Guide.html'
stage=D/'staging';stage.mkdir(exist_ok=True)
def base(n):
 p=D/('base-'+n)
 if not p.exists():
  h=opened(active);assert extract(h,n.encode(),str(p),0),n;assert cl(h)
 return p.read_bytes()
def digest(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def save(n,data):
 p=stage/n;p.parent.mkdir(exist_ok=True,parents=True);p.write_bytes(data)
def compilej(p):subprocess.run([r'F:\Games\Battle.net\Warcraft III\_retail_\x86_64\JassHelper\pjass.exe',str(root/'clean-common.j'),str(root/'clean-Blizzard.j'),str(p)],check=True)
from regions3 import sites,roadpaths
from quarters import quarters,edge
from citizens import people
centers=[(x,y) for _,x,y,*_ in sites]
def shift(pt,dx,dy,angle):
 a=math.radians(angle);return round(pt[0]+dx*math.cos(a)-dy*math.sin(a)),round(pt[1]+dx*math.sin(a)+dy*math.cos(a))
def inside_xy(x,y):return -30200<x<30200 and -29800<y<28400


from factions import registry
faction_people,hero_refs=registry(base('war3map.j').decode())
people=list(people)+faction_people
