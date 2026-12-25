"""lokale assen: x langs de voorgevel aan het Spui (links naar rechts, gezien vanaf het plein), y naar achter; oorsprong = linkerhoek voorgevel"""
import numpy as np,math,os
P=os.path.dirname(os.path.abspath(__file__)); a,b,e,h=78100,390120,78230,390240; D=np.load(P+'/dsm.npy'); T=np.load(P+'/dtm.npy')
O=(78159.4,390188.72); HOEK=math.atan2(390174.88-O[1],78164.08-O[0]); c,s=math.cos(HOEK),math.sin(HOEK)
def rd(x,y): return O[0]+x*c-y*s,O[1]+x*s+y*c
def lok(X,Y): X=np.asarray(X)-O[0]; Y=np.asarray(Y)-O[1]; return X*c+Y*s,-X*s+Y*c
def _v(A,x,y):
    X,Y=rd(np.asarray(x,float),np.asarray(y,float)); i=np.clip(((h-Y)*2).astype(int),0,A.shape[0]-1); j=np.clip(((X-a)*2).astype(int),0,A.shape[1]-1); return A[i,j]
def H(x,y): return _v(D,x,y)
def HT(x,y): return _v(T,x,y)
