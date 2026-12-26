from math import *
import numpy as np,random,json
from assets import names
R=random.Random(137);U=R.uniform;pi2=2*pi
parts=[[] for _ in range(8)]
def add(m,p,uv,f,tone=1):
 parts[m].append((np.column_stack((np.reshape(p,(-1,3)),np.reshape(uv,(-1,2)),np.broadcast_to(tone,len(np.reshape(p,(-1,3)))))),np.reshape(f,(-1,3))))
def grid(m,g,scale=(1,1),tone=1):
 a,b=g.shape[:2];j,i=np.mgrid[:a,:b];k=(i+j*b)[:-1,:-1].flatten()[:,None];f=k+np.array([0,1,b,b,1,b+1]);add(m,g,np.stack([i/(b-1)*scale[0],j/(a-1)*scale[1]],-1),f,tone)
def path(y):return .88*np.sin(y*.43)-.35*np.sin(y*.83)
def land(x,y):
 d=np.abs(x-path(y));return .105*np.sin(.73*y)+.035*np.sin(3*x+1.2*y)+.02*np.cos(5*y-2*x)+np.clip((d-1.08)*.48,0,1)*(.57+.38*np.sin(y*.73+x*.36)+.18*np.sin(1.87*x+y*1.43)+.1*np.sin(x*4.3-y*2.3)+.12*d)
def tube(points,r,m=2,n=8,tone=1):
 p=np.array(points);d=np.gradient(p,axis=0);d/=np.maximum(1e-7,np.linalg.norm(d,axis=1,keepdims=True));a=np.cross(d,[1,0,0] if abs(d[0,0])<.79 else [0,1,0]);a/=np.maximum(1e-7,np.linalg.norm(a,axis=1,keepdims=True));b=np.cross(a,d);th=np.linspace(0,pi2,n+1)[None,:,None];g=p[:,None,:]+np.array(r)[:,None,None]*(np.cos(th)*a[:,None,:]+np.sin(th)*b[:,None,:]);grid(m,g,(max(1,round(max(r)*2.3)),np.linalg.norm(np.diff(p,axis=0),axis=1).sum()/2),tone)
def leaf(x,y,z,a,l,h,sag,w,m=6,n=9):
 u=np.linspace(0,1,n)[:,None];v=np.array([[-1,0,1]]);r=l*u;side=v*w*np.sin(pi*u)**.72;g=np.stack((x+cos(a)*r-sin(a)*side,y+sin(a)*r+cos(a)*side,z+h*u-sag*u*u+abs(side)*.41+side*U(-.65,.65)),2);grid(m,g,tone=U(.62,1.22))
def palm(x,y,z,r,count):
 for i in range(count):
  a=i*2.4;L=U(.56,1.23)*r;leaf(x,y,z,a,L,U(.95,2.11)*r,U(.65,1.14)*r,U(.063,.169)*r)
def rock(x,y,z,r):
 v,u=np.mgrid[-pi/2:pi/2:12j,0:pi2:19j];q=r*(1+.13*np.sin(3*u+v*4+x)+.06*np.sin(u*7-v*3+y));g=np.stack([x+q*np.cos(u)*np.cos(v),y+q*np.sin(u)*np.cos(v),z+q*np.sin(v)*U(.65,1.3)],2);grid(3,g,(r*2,r),U(.64,1.08))
def tree(x,y,r):
 z=land(x,y)-.24;h=U(10,21);a=U(0,pi2);bend=U(.3,2.4);p=[];rr=[]
 for t in [0,.038,.13,.32,.51,.75,1]:
  p.append((x+cos(a)*bend*t,y+sin(a)*bend*t+.19*sin(t*8),z+h*t));rr.append(r*(1-.68*t+.78*exp(-31*t)))
 tube(p,rr,n=14,tone=U(.64,1.12))
 if abs(x)<9:
  for j in range(7):
   A=a+j*.89;P=[];W=[]
   for i in range(7):
    u=i/6;d=(u*4+.6)*r;X=x+d*cos(A+.15*sin(i*1.3));Y=y+d*sin(A+.15*sin(i*1.3));P.append((X,Y,land(X,Y)+r*(2.6*exp(-6*u)-.19*u)));W.append(r*(.41-.37*u))
   tube(P,W,4,7)
  for j in range(3):
   A=a+j*2;X=x+r*cos(A);Y=y+r*sin(A);palm(X,Y,z+U(.6,4.4),U(.29,.7),9)
 for j in range(5):
  A=a+j*2.4;d=U(2.3,5.7);H=U(4.3,9.8);X=x+cos(A)*d;Y=y+sin(A)*d;tube([(x+cos(a)*bend*H/h,y+sin(a)*bend*H/h,z+H-1.4),((x+X)/2,(y+Y)/2,z+H-.34),(X,Y,z+H)],[.54*r,.27*r,.048],2,7)
  for i in range(13):leaf(X,Y,z+H,i*2.4,U(1.2,3.7),U(.2,1.7),U(.51,1.81),U(.2,.55),6,5)
  if R.random()<.38 and abs(X-path(Y))>1.48:
   L=U(2.3,H+.3);tube([(X+.09*sin(k*.72),Y+.14*sin(k*.6),z+H-L*k/12) for k in range(13)],[.019]*13,4,5)
if __name__=='__main__':
 y,x=np.mgrid[-5:46:411j,-25:25:401j];grid(0,np.stack([x,y,land(x,y)],2),(17,17));
 for j in range(295):
  x=U(-23,23);y=U(-3,45)
  if abs(x-path(y))>2.25:tree(x,y,U(.16,.68))
 for y,side in [(2.8,1),(5.2,-1),(8.7,1),(11.1,-1),(13.7,1),(17.8,-1),(22,1),(25,-1)]:tree(path(y)+side*2.36,y,.47)
 for j in range(435):
  y=U(-2,38);x=path(y)+R.choice([-1,1])*U(1.8,17);rock(x,y,land(x,y)-.15,min(abs(x-path(y))*.39,U(.23,1.93)))
 for j in range(1100):
  x=U(-3,3);y=U(0,27);rock(x,y,land(x,y)-.024,U(.019,.092))
 for j in range(1520):
  y=U(-1,39);x=path(y)+R.choice([-1,1])*U(1.21,13);r=min(U(.38,1.94),.51*abs(x-path(y)));palm(x,y,land(x,y)-.06,r,12)
 for j in range(2250):
  y=U(-1,32);x=path(y)+R.choice([-1,1])*U(.68,4.9);palm(x,y,land(x,y)-.025,U(.09,.43),6)
 j=json.load(open('fern.gltf'));bin=open('fern.bin','rb').read()
 def read(i):
  a=j['accessors'][i];v=j['bufferViews'][a['bufferView']];return np.frombuffer(bin,dtype='f4' if a['componentType']==5126 else 'u2',count=v['byteLength']//(4 if a['componentType']==5126 else 2),offset=v.get('byteOffset',0)).reshape(a['count'],-1)
 for i in range(275):
  y=U(0,33);x=path(y)+R.choice([-1,1])*U(1.06,6.5);a=U(0,pi2);c,s=cos(a),sin(a);m=R.choice(j['meshes'])['primitives'][0];v=m['attributes'];p=read(v['POSITION'])@np.array([[c,s,0],[0,0,1],[s,-c,0]])*U(1.1,2.94)+[x,y,land(x,y)-.03];add(5,p,read(v['TEXCOORD_0']),read(m['indices']),U(.63,1.12))
 out={}
 for m,batch in enumerate(parts):
  if not batch:continue
  vs,fs=zip(*batch);idx=np.cumsum([0]+list(map(len,vs)));out['v'+str(m)]=np.vstack(vs).astype('f4');out['f'+str(m)]=np.vstack([f+k for f,k in zip(fs,idx)]).astype('i4');print(m,idx[-1],out['f'+str(m)].shape)
 np.savez('grove.npz',**out)
