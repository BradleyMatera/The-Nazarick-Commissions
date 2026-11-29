from config import *
p=here/'trial.py';s=p.read_text()
a=s.index(" body+='call SurveyLog(\"overlay\"");b=s.index(' for k,c in enumerate(cases):',a)
s=s[:a]+''' body+='if SurveyLast!=3 and slot<'+str(len(shots)+15)+' then\\\\nif slot=='+str(len(shots))+' and phase==0 then\\\\ncall SurveyLog("overlay",I2S(IntegerTertiaryOp(BlzFrameIsVisible(LoadFrameHandle(udg_NzLedger,-24820,0)),1,0)))\\\\ncall SurveyLog("request","Click E-Rantel")\\\\nendif\\\\nreturn\\\\nendif\\\\ncall SurveyLog("closed",I2S(IntegerTertiaryOp(BlzFrameIsVisible(LoadFrameHandle(udg_NzLedger,-24820,0)),0,1)))\\\\n'
'''+s[b:]
p.write_text(s)

