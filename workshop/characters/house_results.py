from house_accept import *
def results():
 evidence()
 early=[int(payload('HouseholdCourt','single'+str(n)).split()[0]) for n in range(1,19)]
 latter=[payload('HouseholdService','unit'+str(n)) for n in range(19,45)]
 assert min(early)>0 and all(rec.startswith('PASS ') for rec in latter)
 assert payload('HouseholdService','team').startswith('1 / 1 / ')
 count=sum(early)+sum(int(re.search(r'\| casts (\d+)',rec)[1]) for rec in latter)
 print('Independent combat cases: 44 of 44;',count,'autonomous skill effects.')
 for idx in [23,26,29,32,38,44]:
  rec=payload('HouseholdRoad','result'+str(idx));print(rec)
  print(payload('HouseholdRoad','start'+str(idx)),'/',payload('HouseholdRoad','end'+str(idx)))
 assert digest(active)==digest(H/'candidate.tmp')==(H/'installed.sha256').read_text().strip()
 print('Installed map hash, all guide images and compiled candidate verified.')
if __name__=='__main__':results()

