from common import *
tag=sys.argv[1]
source=(root/'charter_qa.py').read_text().replace("s=(out/'war3map.j').read_text()","s=(root/'towns/staging/war3map.j').read_text();archive=root/'towns/install.tmp'")
source=source.replace('from charter_build import *',"""from common import *
out=root/'council'
def replace(s,a,b):
 assert a in s,a
 return s.replace(a,b,1)
def changefn(s,name,a,b):
 start=s.index('function '+name+' takes')
 stop=s.index('endfunction',start)
 return s[:start]+replace(s[start:stop],a,b)+s[stop:]
""")
# Once the old commission suite has finished, exercise both the new restart prompt and the actual native restart.
source=source.replace('s=replace(s,\'function main takes\',fn+',"""fn=fn.replace('        call CMLog("complete",', '        call AtlasMenu(8183)\\\\n        call DialogDisplay(Player(5),LoadDialogHandle(udg_NzLedger,0,30),false)\\\\n        call CMLog("complete",').replace('        call PauseTimer(GetExpiredTimer())\\\\n    endif\\\\n    set u=null','        call PauseTimer(GetExpiredTimer())\\\\n        call TimerStart(CreateTimer(),9.,false,function TSRestart)\\\\n    endif\\\\n    set u=null')
fn=jf("TSRestart","nothing",'call CMLog("restart","Confirmed full restart")\\\\ncall AtlasMenu(8185)')+fn
s=replace(s,'function main takes',fn+""".replace('\\\\n','\\n'))
exec(compile(source,str(root/'charter_qa.py'),'exec'),{'__name__':'__main__'})

