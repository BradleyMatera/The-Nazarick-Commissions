from pathlib import Path
p=Path(__file__).parent/'gallery.py';s=p.read_text()
s=s.replace(" with Image.open(group/f'{i}_{mode}.png') as im:", " folder=C/'figuresStreet' if i in (13,14,15,27,28,29,30,31) else group\n with Image.open(folder/f'{i}_{mode}.png') as im:")
s=s.replace(" parts.append('<details><summary>Art and editor", """ workers=json.loads((C/'workers.json').read_text())
 parts.append('<h3>People at work</h3><p>Across the 56 neighborhoods, 15 regional occupations have their own dress, tools and work motions. A worker who reaches the end of a route can pause to work. When trade closes, workers head back to shelter.</p>')
 for n in range(4):
  label=' · '.join(escape(v['name']) for v in workers[n*4:n*4+4]);im=shot(n+28,'cast')
  parts.append(f'<details><summary>{label}</summary><figure><img width="609" style="max-width:100%;height:auto" src="{uri(im)}" alt="{label}, at work in Warcraft III"><figcaption>Work gesture</figcaption></figure></details>')
 with Image.open(C/'figuresStreet/27_cast.png') as im:
  parts.append('<figure><img width="880" style="max-width:100%;height:auto" src="'+uri(im.convert('RGB'))+'" alt="The retinue visits Lizie in E-Rantel in Warcraft III"><figcaption>Ainz and his retinue visiting Lizie in E-Rantel.</figcaption></figure>')
 parts.append('<details><summary>Art and editor""")
p.write_text(s)

