import pycolmap,numpy as np
from PIL import Image,ImageDraw
T='/tmp/claude-0/-home-user/d720d9fd-a201-52ef-9723-92ee4c74ee0c/scratchpad/t30'
def lade(s):
    r=pycolmap.Reconstruction(f'{T}/{s}/sparse/0')
    cam=list(r.cameras.values())[0]; f,cx,cy=cam.params
    ims={}
    for im in r.images.values():
        p=im.cam_from_world() if callable(im.cam_from_world) else im.cam_from_world
        ims[im.name]=(p.rotation.matrix(),np.array(p.translation),im)
    return r,(f,cx,cy),ims
def proj(X,K,R,t):
    c=np.atleast_2d(X)@R.T+t; return np.stack([K[0]*c[:,0]/c[:,2]+K[1],K[0]*c[:,1]/c[:,2]+K[2]],1),c[:,2]
def punkte(r,im):
    out=[]
    for p2 in im.points2D:
        if p2.has_point3D(): out.append((p2.xy[0],p2.xy[1],p2.point3D_id))
    a=np.array(out); return a[:,:2],a[:,2].astype(int)
def gitter(pfad,box,z,aus):
    im=Image.open(pfad).convert('RGB').crop(box).resize(((box[2]-box[0])*z,(box[3]-box[1])*z),Image.LANCZOS); d=ImageDraw.Draw(im)
    for x in range((box[0]//50+1)*50,box[2],50):
        d.line([((x-box[0])*z,0),((x-box[0])*z,im.size[1])],fill=(255,0,0) if x%100==0 else (255,160,160),width=1); 
        if x%100==0: d.text(((x-box[0])*z+2,2),str(x),fill=(255,255,0))
    for y in range((box[1]//50+1)*50,box[3],50):
        d.line([(0,(y-box[1])*z),(im.size[0],(y-box[1])*z)],fill=(255,0,0) if y%100==0 else (255,160,160),width=1)
        if y%100==0: d.text((2,(y-box[1])*z+2),str(y),fill=(255,255,0))
    im.save(aus,quality=90)
