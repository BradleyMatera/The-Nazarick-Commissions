from config import *
p=here/'final.py';s=p.read_text().replace('The E-Rantel rings','E-Rantel’s ring approach')
s=s.replace("f=root/'characters'/tag/f'{k}_stand.png';im=Image.open(f)","f=root/'characters'/('SurveyViews' if k in json.loads((here/'SurveyViews.json').read_text()) else tag)/f'{k}_stand.png';im=Image.open(f)")
s=s.replace("f=root/'characters'/tag/f'{j}_stand.png';im=Image.open(f)","f=root/'characters'/('SurveyViews' if j in json.loads((here/'SurveyViews.json').read_text()) else tag)/f'{j}_stand.png';im=Image.open(f)")
p.write_text(s)

