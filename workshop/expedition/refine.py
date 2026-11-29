from pathlib import Path
root=Path(__file__).resolve().parent
p=root/'jobs.j';s=p.read_text()
s=s.replace('call SetUnitAnimationByIndex(lead,8+phase)','call SetUnitAnimationByIndex(lead,16)').replace('call SetUnitAnimationByIndex(lead,8)','call SetUnitAnimationByIndex(lead,16)')
s=s.replace('call SaveBoolean(udg_NzLedger,-9649,s,true)','call SaveBoolean(udg_NzLedger,-9649,s,true)\n    call SaveReal(udg_NzLedger,-9648,s,NzClock()+90.)').replace('call BlzSetUnitName(post,"Open shelter','call SaveReal(udg_NzLedger,-9648,s,NzClock())\n        call BlzSetUnitName(post,"Open shelter')
s=s.replace('function MarchPulse takes',(root/'benefits.j').read_text()+'\n\nfunction MarchPulse takes').replace('    if s==0 or GetWidgetLife(king)<=.405 then','    call MarchBenefits()\n    if s==0 or GetWidgetLife(king)<=.405 then')
p.write_text(s)
p=root.parent/'exp_build.py';s=p.read_text();a=s.index("'''    call EnvSeed()",s.index("s=changefn(s,'InitTrig_Nazarick'"));b=s.index("r'''    call EnvSeed()",a);s=s[:a]+s[b:]
s=s.replace("if __name__=='__main__':build()","if __name__=='__main__':\n build()\n from exp_assets import models,pack\n models();pack()");p.write_text(s)

