from realm import *
logs=active.parents[2]/'CustomMapData/NazarickTests'
tag='WardCircuitA'
def read(key):
    f=logs/(tag+'_'+key+'.txt');return re.search(r'call Preload\( "(.*?)" \)',f.read_text())[1]
def routes():
    bad=[];proxy=[];errors=[]
    for phase in range(4):
        for n in range(1,51):
            s=read(f'shift{phase}_{n}').split(';')
            for k,item in enumerate(s[:3]):
                stop,err,skin=map(int,item.split(','));errors.append(err)
                if err>75 or not skin:bad.append((phase,n,k,stop,err,skin))
            proxy.append(int(s[-1]))
    return bad,max(errors),[(j+1,d) for j,d in enumerate(proxy[:50]) if d>60],max(proxy[:50])
if __name__=='__main__':print(routes())
