from pathlib import Path
p=Path(__file__).parent/'nativeforge.py';s=p.read_text().replace('  # Construct dimensional gold','  from tailored import gown\n  gown(s,db[base],idx)\n  # Construct dimensional gold').replace('(230,214,178)','(244,236,222)').replace(' rgbtex(Image.fromarray(np.uint8(np.clip(color*directional',' directional[cell==0]=.92+.034*np.sin(x[cell==0]*1.7)*np.sin(y[cell==0]*2.1)+.045*np.cos(u[cell==0]*18+v[cell==0]*4);directional[(cell==0)&(v>.935)&(v<.945)]=.68\n rgbtex(Image.fromarray(np.uint8(np.clip(color*directional');p.write_text(s)

