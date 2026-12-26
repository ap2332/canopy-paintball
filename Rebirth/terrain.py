import cv2, numpy as np,sys
sys.path.append('..')
from grove import *
def path(y):return .42*np.sin(y*.7)
def land(x,y):
 d=np.abs(x-path(y));return .06*np.sin(y*1.14)+.028*np.sin(2*x+1.2*y)+.015*np.cos(4*y-2*x)+np.clip((d-1.88)*.45,0,1)*(.62+.49*np.sin(y*.73+x*.36)+.24*np.sin(1.87*x+y*1.43)+.1*np.sin(x*4.3-y*2.3)+.086*d)
import grove
grove.land=land;grove.path=path
parts.extend([[] for _ in range(5)])
def relief(name,u,v):
 im=cv2.imread(name+'_Displacement.jpg',0);return cv2.remap(im,(u%1*im.shape[1]).astype('f4'),((1-v%1)*im.shape[0]).astype('f4'),cv2.INTER_LINEAR,borderMode=cv2.BORDER_WRAP)/255.-.5
# Large continuous fluted bole; densest topology near eye level.
z,a=np.meshgrid(np.r_[np.linspace(-.3,3.9,391),np.linspace(4.,19.,85)],np.linspace(0,pi2,641),indexing='ij');u=a*3/pi2;v=z*.52
r=.93-.024*z+.038*np.sin(9*a+z*.68)+.027*np.sin(17*a-z*.41)+.028*np.sin(6*a)+.35*np.exp(-z*1.7)*(.5+.45*np.sin(7*a))+.085*relief('bark_brown_02',u,v)
grid(7,np.stack([.91+r*np.cos(a),12+r*np.sin(a),z],2),(3,10));p,f=parts[7][0];p[:,3:5]=np.c_[u.ravel(),v.ravel()]
for a in [0,.95,1.75,2.5,3,4.9,5.7]:
 w=np.arange(21)/20;tube([(.91+cos(a+.09*sin(5*s))*(.64+2*s),12+sin(a+.09*sin(5*s))*(.64+2*s),1.5*exp(-4*s)-.09) for s in w],.36-.33*w,4,22)
for i in range(15):
 a=i*2.4;tube([(.91,12,5+i*.44),(.91+cos(a)*1.4,12+sin(a)*1.4,6+i*.44),(.91+cos(a)*4,12+sin(a)*4,7+i*.44)],[.4,.22,.06],2,18)
# Cover log, low step and bark ridges
for y,h,r,start,stop in [(23,.51,.55,-2.7,2.45),(16,.09,.14,-2.2,1.8)]:
 w=np.linspace(0,1,108);tube([(start+(stop-start)*s,y+.09*sin(8*s),h+.074*sin(s*6)) for s in w],r*(1+.05*np.cos(w*31)),8,96)
Y,X=np.mgrid[-6:42:1001j,-20:20:751j];Z=land(X,Y)+relief('brown_mud_leaves_01',(X+20)/2,(Y+6)/2)*.041;grid(0,np.stack([X,Y,Z],2),(20,24))
# Vary the silhouette, fold, ribbing and torsion of every blade.
def blade(x,y,z,a,l,h,sag,w,m=6,n=9):
 near=abs(x)<4.5 and z<3.6 and l>.28;N=27 if near else 9;M=9 if near else 5
 u=np.linspace(.001,.999,N)[:,None];v=np.linspace(-1,1,M)[None,:];side=v*w*(np.sin(u*pi)**.74)*(1+.033*np.sin(u*51+a)+.022*np.sin(u*113));d=l*u;g=np.stack((x+cos(a)*d-sin(a)*side,y+sin(a)*d+cos(a)*side,z+h*u-sag*u*u+abs(side)*.32+side*(U(-.5,.5)+.24*np.sin(5*u+a))+.011*abs(v)*np.sin(43*u+a)),2);grid(6,g)
grove.leaf=blade
for i in range(190):
 x=U(-19,19);y=U(0,40)
 if abs(x)>3.7 or y>32:tree(x,y,U(.22,.67))
for y,sign in [(2,1),(4,-1),(7.1,1),(9.8,-1),(14,1),(17,-1),(19,1),(22,-1),(25,1),(27,-1),(31,1)]:tree(sign*U(2.55,3.35),y,U(.36,.56))
for i in range(315):
 y=U(-2,39);x=R.choice([-1,1])*U(2.85,16);rock(x,y,land(x,y)-.24,min(abs(x)*.28,U(.36,1.99)))
for i in range(540):
 x=U(-3,3);y=U(0,32);rock(x,y,land(x,y)-.018,U(.021,.074))
for i in range(610):
 y=U(-1,39);x=R.choice([-1,1])*U(1.91,12);palm(x,y,land(x,y)-.06,min(U(.48,2.31),.5*abs(x)),11)
for i in range(505):
 y=U(0,35);x=R.choice([-1,1])*U(1.18,3.2);palm(x,y,land(x,y)-.035,U(.13,.59),8)
for i in range(33):
 a=U(0,pi2);palm(.91+cos(a),12+sin(a),U(2.15,5.7),U(.2,.63),7)
j=json.load(open('../fern.gltf'));bin=open('../fern.bin','rb').read()
def read(i):
 a=j['accessors'][i];v=j['bufferViews'][a['bufferView']];return np.frombuffer(bin,dtype='f4' if a['componentType']==5126 else 'u2',count=v['byteLength']//(4 if a['componentType']==5126 else 2),offset=v.get('byteOffset',0)).reshape(a['count'],-1)
for i in range(250):
 y=U(0,33);x=path(y)+R.choice([-1,1])*U(1.58,6.5);a=U(0,pi2);c,s=cos(a),sin(a);m=R.choice(j['meshes'])['primitives'][0];v=m['attributes'];p=read(v['POSITION'])@np.array([[c,s,0],[0,0,1],[s,-c,0]])*U(1.1,2.94)+[x,y,land(x,y)-.03];add(5,p,read(v['TEXCOORD_0']),read(m['indices']),U(.63,1.12))
out={}
for m,batch in enumerate(parts):
 if not batch:continue
 vs,fs=zip(*batch);idx=np.cumsum([0]+list(map(len,vs)));out['v'+str(m)]=np.vstack(vs).astype('f4');out['f'+str(m)]=np.vstack([f+k for f,k in zip(fs,idx)]).astype('i4');print(m,idx[-1],out['f'+str(m)].shape)
np.savez('grove.npz',**out)
