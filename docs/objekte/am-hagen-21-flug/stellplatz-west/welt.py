import sys; sys.path.insert(0,T:='/tmp/claude-0/-home-user/d720d9fd-a201-52ef-9723-92ee4c74ee0c/scratchpad/t30/code')
from lib import *
import cv2
class Path:
    def __init__(s,p): s.p=np.array(p,np.float32)
    def contains_points(s,xy): return np.array([cv2.pointPolygonTest(s.p,(float(a),float(b)),False)>=0 for a,b in xy])
def ebene(s,bild,poly):
    r,K,ims=lade(s); R,t,im=ims[bild]; xy,ids=punkte(r,im)
    m=Path(poly).contains_points(xy); X=np.array([r.points3D[i].xyz for i in ids[m]])
    best=None; rng=np.random.default_rng(0)
    for _ in range(600):
        a=X[rng.choice(len(X),3,replace=False)]; n=np.cross(a[1]-a[0],a[2]-a[0]); 
        if np.linalg.norm(n)<1e-9: continue
        n/=np.linalg.norm(n); d=np.abs((X-a[0])@n); k=(d<0.01).sum()
        if best is None or k>best[0]: best=(k,n,a[0])
    k,n,p=best; inl=np.abs((X-p)@n)<0.01; c=X[inl].mean(0); u,s_,vt=np.linalg.svd(X[inl]-c); n=vt[2]
    return r,K,ims,n,c,len(X),inl.sum()
def strahl(px,K,R,t,n,c):
    d=R.T@np.array([(px[0]-K[1])/K[0],(px[1]-K[2])/K[0],1.0]); o=-R.T@t
    return o+d*(((c-o)@n)/(d@n))
