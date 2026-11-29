from house_build import *
from house_motion import gesture,poses
from house_patterns import maid_troop
build('NZ22');details=json.loads((H/'gestures.json').read_text());details['NZ22']=gesture('NZ22');(H/'gestures.json').write_text(json.dumps(details))
PAT['E005']=maid_troop;build('E005');poses['E005']=('Cross guard','Returning stroke',(26,-21,27,7));gesture('E005')

