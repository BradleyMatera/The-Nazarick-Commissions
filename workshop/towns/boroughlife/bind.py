from realm import *
p=work/'build.py';s=p.read_text(encoding='utf8')
orig=' rep(\'    call ExecuteFunc("WorldSurveyBlock0")\',\'\\n\'.join(calls)+\'\\n    call ExecuteFunc("WorldSurveyBlock0")\')'
assert orig in s;s=s.replace(orig,''' rep('    set udg_NzLedger=InitHashtable()', '    set udg_NzLedger=InitHashtable()\\n'+'\\n'.join(calls))''')
p.write_text(s,encoding='utf8')
p=work/'realm.py';s=p.read_text(encoding='utf8').replace("'publication.tmp'","'wards-final.tmp'");p.write_text(s,encoding='utf8')

