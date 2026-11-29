from pathlib import Path
p=Path(__file__).resolve().parent.parent/'exp_report.py';s=p.read_text()
needle=" body+='''</table><h2>Mapmaking notes"
s=s.replace(needle,''' body+="</table><h2>Mixed patrols</h2><p>Every group moved with Ainz before meeting two enemies and a badly hurt ally. The game recorded spell effects, escort status and distance from Ainz. A focused cast landed on or near Ainz’s designated opponent.</p><table><tr><th>Patrol</th><th>Cast and stayed with Ainz</th><th>Focused casts</th></tr>"
 for n,group in enumerate([[19,21,25,38],[20,22,23,24],[26,29,30,31],[28,32,33,42],[34,35,36,37],[27,39,40,43],[41,44]],1):
  log=next((v for tag in reversed(tags) if (v:=entry(tag,'patrol'+str(n))) and re.match(r'(\\\\d+)/\\\\1 ',v)),None)
  assert log,(n,"mixed patrol incomplete")
  score=log.split(" ")[0];focus=re.search(r'focused casts (\\\\d+)',log)[1]
  body+=f"<tr><td>{', '.join(escape(members[i-1]['name']) for i in group)}</td><td>{score}</td><td>{focus}</td></tr>"
 body+=\\'''\\'''\\'''</table><h2>Mapmaking notes'''.replace("\\'''\\'''\\'''","'''"))
p.write_text(s)
