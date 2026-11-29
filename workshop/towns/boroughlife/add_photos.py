from realm import *
p=work/'handbook.py';s=p.read_text(encoding='utf8')
key="        parts.append('<tr><td>'+str(n)"
assert s.count(key)==1
s=s.replace(key,'''        path=root/'characters/WardCircuitB'/f'{n}_stand.png'
        view=Image.open(path).convert('RGB');width,height=view.size
        view=view.crop((int(width*.115),int(height*.133),int(width*.884),int(height*.724)))
        view.thumbnail((615,390),Image.Resampling.LANCZOS)
        photo='<details><summary>In-game view</summary><img loading="lazy" alt="'+escape(town+' street and working quarter',quote=True)+'" width="'+str(view.width)+'" style="max-width:100%;height:auto" src="'+uri(view)+'"></details>'
'''+key).replace("escape(gate)+'</td><td>'","escape(gate)+photo+'</td><td>'")
p.write_text(s,encoding='utf8')

