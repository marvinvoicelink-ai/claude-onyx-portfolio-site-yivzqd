import sys; sys.path.insert(0,'/tmp/claude-0/-home-user/d720d9fd-a201-52ef-9723-92ee4c74ee0c/scratchpad/t30/code')
from szene import *; from rast import render; import bau3d, cv2
def vorbereiten(s):
    r,K,ims=lade(s); w=welt(s); W0,ex,ey,up,S=rahmen(s)
    T,C,Kd=bau3d.szene(); A,AC,AK=bau3d.auto(-1.42,-0.55)
    sh=bau3d.schatten(-1.42,-0.55)
    return dict(K=K,ims=ims,w=w,up=up,ex=ex,ey=ey,T=np.array(T),C=np.array(C),Kd=np.array(Kd),A=np.array(A),AC=np.array(AC),AK=np.array(AK),sh=np.array(sh))
MIT_AUTO=False   # 28.12.: ohne Auto (das lokal gezeichnete Auto sah aus der Naehe kuenstlich aus)
def male(z,name,img,sonne=(-0.45,-0.35,0.82)):
    """img: float HxWx3. Liefert neues Bild und Maske."""
    K,w=z['K'],z['w']; R,t,_=z['ims'][name]; H,Wd=img.shape[:2]
    sx=Wd/(2*K[1]); f=K[0]*sx; cx=K[1]*sx; cy=K[2]*(H/(2*K[2]))
    sun=sonne[0]*z['ex']+sonne[1]*z['ey']+sonne[2]*z['up']
    # Farbe des Pflasters aus dem Bild (Hof vor den Stellplaetzen), damit Helligkeit zum Bild passt
    p,zz=proj(w(np.array([[3.4,-2.3,0],[4.4,-2.5,0],[2.6,-2.6,0]])),(f,cx,cy),R,t); fakt=1.0
    proben=[]
    for (u,v),zq in zip(p,zz):
        if zq>0 and 4<u<Wd-4 and 4<v<H-4:
            c=np.median(img[int(v)-2:int(v)+3,int(u)-2:int(u)+3].reshape(-1,3),0)
            if c.max()-c.min()<22 and c.mean()>150: proben.append(c)
    pfl=np.median(proben,0) if proben else None
    C=z['C'].copy()
    if pfl is not None:
        m=(np.abs(z['C']-np.array(bau3d.PFL)).sum(1)<12); C[m]=C[m]/np.array(bau3d.PFL)*pfl
        fakt=pfl.mean()/np.mean(bau3d.PFL)
    else:
        m=None
    g=(z['C'][:,1]>z['C'][:,0]+10); C[g]=C[g]*min(max(fakt,0.9),1.1)
    if MIT_AUTO:
        T=np.concatenate([w(z['T']),w(z['A'])]); Cc=np.concatenate([C,z['AC']*min(max(fakt,0.9),1.1)]); Kd=np.concatenate([z['Kd'],z['AK']])
    else:
        T=w(z['T']); Cc=C; Kd=z['Kd']
    # Pflaster ohne Schattierung (Farbe kommt aus dem Bild): amb hoch
    rgb,a=render(T,Cc,Kd,f,cx,cy,R,t,Wd,H,ss=3,sun=sun,amb=0.80)
    a=cv2.GaussianBlur(a,(0,0),0.6); rgb=cv2.GaussianBlur(rgb,(0,0),0.5)
    if not MIT_AUTO: return img*(1-a[...,None])+rgb*a[...,None],a
    # Schatten unter dem Auto: eigene Maske, weich
    Ts=np.concatenate([w(z['sh']),w(z['A']),T[Kd==0]]); ks=np.array([1,1]+[0]*len(z['A'])+[0]*int((Kd==0).sum()))
    _,ash=render(Ts,np.zeros((len(Ts),3)),ks,f,cx,cy,R,t,Wd,H,ss=2)
    ash=cv2.GaussianBlur(ash,(0,0),max(1.2,Wd/700))*0.42
    a=cv2.GaussianBlur(a,(0,0),0.6); rgb=cv2.GaussianBlur(rgb,(0,0),0.5)
    base=img*(1-a[...,None])+rgb*a[...,None]
    # Schatten nur auf dem neu gemalten Pflaster wirksam (ash liegt innerhalb)
    out=base*(1-ash[...,None]*(a[...,None]>0.5))
    # Auto liegt ueber dem Schatten: Autoflaeche erneut einsetzen
    Ta=np.concatenate([w(z['A']),T[Kd==0]]); ka=np.concatenate([z['AK'],np.zeros(int((Kd==0).sum()),int)]); ca=np.concatenate([z['AC']*min(max(fakt,0.9),1.1),np.zeros((int((Kd==0).sum()),3))])
    rgba,aa=render(Ta,ca,ka,f,cx,cy,R,t,Wd,H,ss=3,sun=sun,amb=0.74)
    aa=cv2.GaussianBlur(aa,(0,0),0.8); rgba=cv2.GaussianBlur(rgba,(0,0),1.0)
    out=out*(1-aa[...,None])+rgba*aa[...,None]
    return out,np.maximum(a,aa)
