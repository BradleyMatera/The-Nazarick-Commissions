from project_fs import *
def triggers():
 # The two legacy respawn actions live in GUI trigger metadata. Preserve all other
 # actions, parameters, event bindings, and placement-variable references verbatim.
 d=(inp/'war3map.wtg').read_bytes();j=(out/'war3map.j').read_text(encoding='utf8')
 assert d[:8]==b'WTG!'+i(7)
 for key in ('gg_unit_Orex_0006','gg_unit_Odrt_0016'):
  ident=key.encode()
  a=i(2)+z('ReviveHeroLoc')+i(1)+i(1)+ident+b'\0'+i(0)*2+i(2)+z('GetRandomLocInRect')+i(1)+i(3)+z('GetRandomLocInRect')+i(1)+i(1)+z('gg_rct_spawning_trolls')+i(0)*4+i(0)+z('ShowHideHide')+i(0)*3
  assert d.count(a)==1,(key,d.count(a))
  expr=re.search(r'call ReviveHero\( '+key+r', [-\d.]+, [-\d.]+, false \)',j)[0]
  literal=i(3)+z(expr)+i(0)*2
  rep=i(2)+z('CustomScriptCode')+i(1)+literal+i(0)
  d=d.replace(a,rep)
 return d
if __name__=='__main__':
 data=triggers();p=out/'war3map.wtg';p.write_bytes(data);h=opened(candidate,False)
 try:assert add(h,str(p),b'war3map.wtg',0x80000200,2,2)
 finally:cl(h)

