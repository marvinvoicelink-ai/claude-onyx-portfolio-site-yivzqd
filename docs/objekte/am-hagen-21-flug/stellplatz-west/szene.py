import sys; sys.path.insert(0,'/tmp/claude-0/-home-user/d720d9fd-a201-52ef-9723-92ee4c74ee0c/scratchpad/t30/code')
from lib import *
def rahmen(s):
    a=np.load(f'{T}/{s}/frame.npy'); return a[:3],a[3:6],a[6:9],a[9:12],a[12]
def welt(s):
    W0,ex,ey,up,S=rahmen(s)
    return lambda L: W0+(np.asarray(L,float)[...,0:1]*ex+np.asarray(L,float)[...,1:2]*ey+np.asarray(L,float)[...,2:3]*up)/S
