from house_archive import *
# Run the map's existing single-officer, mixed-team and district integration
# fixtures against the candidate, preserving the real production handlers.
task=(root/'towns/rosterproof.py').read_text().replace("tag='chronRoster'","tag='HouseholdCourt'").replace("(stage/'war3map.j')","(H/'candidate.j')").replace("p=D/'rosterproof.j'","p=H/'courtproof.j'").replace("D/'install.tmp'","H/'candidate.tmp'")
exec(compile(task,'household court fixture','exec'))

