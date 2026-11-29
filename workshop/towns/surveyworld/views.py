from package import *
tag='SurveyViews'
def make():
 data=json.loads((here/'settlements.json').read_text())
 # Close, oblique street photographs in the far clipping range supported by this Warcraft renderer.
 frames=[(7,'E-Rantel ring approach',-4100+1560,-3400+430,2530,310),(8,'Re-Estize palace avenue',-15100-580,8600+1130,2360,307),
 (9,'Arwintar arena quarter',17700+1410,8800+220,2410,310),(10,'Carne village common',1600-430,2400+550,2350,310),
 (11,'Roble peninsula gate',-22030,-9765,2220,312),(12,'Theocracy entrance',-985,-19315,2270,311),
 (14,'Azerlisia ridge',*mapped((1826,824)),2470,313),(15,'Shore of Border Lake',*mapped((2250,1427)),2500,311)]
 j=(out/'war3map.j').read_text(encoding='utf8')
 log=r'''function SVLog takes string k,string v returns nothing
call PreloadGenClear()
call PreloadGenStart()
call Preload(v)
call PreloadGenEnd("NazarickTests\\SurveyViews_"+k+".txt")
endfunction
'''
 body='function SVTick takes nothing returns nothing\nlocal integer tick=LoadInteger(udg_NzLedger,-24831,0)\nlocal integer slot=tick/7\ncall SaveInteger(udg_NzLedger,-24831,0,tick+1)\ncall ClearTextMessages()\n'
 for n,(k,name,x,y,zoom,ang) in enumerate(frames):
  body+=('if' if not n else 'elseif')+f' slot=={n} then\ncall SetCameraPosition({x:.1f},{y:.1f})\ncall SetCameraField(CAMERA_FIELD_ROTATION,90.,0.)\ncall SetCameraField(CAMERA_FIELD_TARGET_DISTANCE,{zoom}.,0.)\ncall SetCameraField(CAMERA_FIELD_ANGLE_OF_ATTACK,{ang}.,0.)\nif ModuloInteger(tick,7)==4 then\ncall SVLog("frame","{k}_stand")\nendif\n'
 body+='else\ncall SVLog("done","8")\ncall PauseTimer(GetExpiredTimer())\nendif\nendfunction\n'
 init='function SVStart takes nothing returns nothing\ncall FogEnable(false)\ncall FogMaskEnable(false)\ncall SuspendTimeOfDay(true)\ncall SetFloatGameState(GAME_STATE_TIME_OF_DAY,12.)\ncall SetTerrainFogEx(0,9000.,16000.,0.,.55,.63,.61)\ncall SVLog("boot","Survey views")\ncall TimerStart(CreateTimer(),.42,true,function SVTick)\nendfunction\n'
 j=j.replace('function main takes',log+body+init+'function main takes').replace('    call RunInitializationTriggers(  )','    call RunInitializationTriggers(  )\n    call TimerStart(CreateTimer(),4.,false,function SVStart)')
 p=here/(tag+'.j');p.write_bytes(enc(j));compilej(p);qa=root/f'NewWorldQA-{tag}.w3x'
 shutil.copyfile(candidate,qa);h=opened(qa,False);assert add(h,str(p),b'war3map.j',0x80000200,2,2);cl(h)
 (here/(tag+'.json')).write_text(json.dumps([r[0] for r in frames]))
if __name__=='__main__':make()

