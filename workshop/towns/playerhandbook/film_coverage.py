from film_review import folder
import sys
last_build={9,11,14,17,*range(27,45)}
wide={23,25,26}
paired={2,3,7,16,20,24}
def source(a):
    if a in last_build:return folder
    if a in wide:return folder/'third'
    if a in paired:return folder/'second'
    return folder/'full'
def missing(a):
    d=source(a)/'takes'
    names=[f'{a:02}-00-walk.webp']+[f'{a:02}-{n:02}-cast.webp' for n in range(48)]
    return [n for n in names if not (d/n).is_file()]
if __name__=='__main__':
    for a in range(1,45):
        m=missing(a)
        if m and (len(m)<49 or a not in last_build or '--all' in sys.argv):print(a,len(m),m[:12])
