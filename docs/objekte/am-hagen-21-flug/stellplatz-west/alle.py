import sys; sys.path.insert(0,'/tmp/claude-0/-home-user/d720d9fd-a201-52ef-9723-92ee4c74ee0c/scratchpad/t30/code')
from malen import *; import os
s=sys.argv[1]; teil=int(sys.argv[2]); von=int(sys.argv[3])
z=vorbereiten(s); os.makedirs(f'{T}/{s}/g',exist_ok=True)
for i in range(1,361):
    if i%von!=teil: continue
    img=np.asarray(Image.open(f'{T}/{s}/img/%04d.jpg'%i),float); o,a=male(z,'%04d.jpg'%i,img)
    Image.fromarray((np.clip(a,0,1)*255).astype(np.uint8)).save(f'{T}/{s}/g/a%04d.png'%i)
    if a.sum()>40: Image.fromarray(np.clip(o,0,255).astype(np.uint8)).save(f'{T}/{s}/g/%04d.jpg'%i,quality=95)
    print(i,int(a.sum()),flush=True)
