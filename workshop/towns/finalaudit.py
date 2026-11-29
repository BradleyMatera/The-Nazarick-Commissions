from common import *
logdir=maps.parents[1]/'CustomMapData'/'NazarickTests'
def result(key):
 text=(logdir/(key+'.txt')).read_text()
 return re.search(r'call Preload\( "(.*?)" \)',text)[1]
assert '12/12' in result('chronLive_storyDone')
assert '45/45 chapters, 15/15 chains, 15/15 officers rejoined' in result('chronLive_done')
assert '44/44' in result('chronRoster_complete')
for j in range(1,45):
 assert 'return 1; first skill level 1;' in result('chronRoster_officer'+str(j))
 if j<=18:assert int(result('chronRoster_single'+str(j)).split()[0])>0
 else:
  row='unit'+str(j)
  res=result('chronRoster_'+row)
  if not res.startswith('PASS '):res=result('chronRetest_'+row)
  assert res.startswith('PASS '),(j,res)
assert '120/120 resident casts' in result('chronD_done')
assert '800.000' in result('chronD_triage')
assert (logdir/'chronLive_boot.txt').stat().st_mtime>(logdir/'chronLive_restart.txt').stat().st_mtime
assert digest(active)==digest(D/'install.tmp')== (D/'installed.sha256').read_text().strip()
assert digest(guide)==digest(D/'field-guide.html')
print('44 officers cast individually and performed field duty, 15 districts returned their officers, 45 chapters, 12 rulings, 120 city arts, full native restart followed by fresh map initialization. Installed map and guide match validated output.')

