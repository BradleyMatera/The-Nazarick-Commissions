from grip_album import *
def review(tag):
    order=(G/(tag+'.order')).read_text().splitlines();proof={};missing=[]
    for n,raw in enumerate(order):
        photos=[C/tag/(str(3*n+v)+'_'+k+'.png') for v,k in ((0,'stand'),(1,'stand'),(0,'cast'),(1,'cast'),(2,'cast'),(2,'stand'))]
        if all(p.is_file() for p in photos):proof[raw]={'photos':photos}
        elif photos[0].is_file() and n<len(order)-1 and (C/tag/(str(3*n+3)+'_stand.png')).is_file():missing.append(raw)
    for n in range(0,len(proof),18):
        raws=list(proof)[n:n+18];contact(raws,proof,6,210,157).save(G/(tag+str(n)+'.jpg'),quality=91)
    print(len(proof),'complete captures; incomplete earlier subjects:',missing)
if __name__=='__main__':review(sys.argv[1])

