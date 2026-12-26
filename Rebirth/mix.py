import numpy as np, wave, ast
from scipy.signal import butter,sosfilt,fftconvolve
F=48000;r=np.random.default_rng(39);mix=np.zeros((F*60,2))
def time(d):return np.arange(int(F*d))/F
def noise(t,f,b):
 a=sosfilt(butter(3,[f,b],fs=F,btype='bandpass',output='sos'),r.normal(size=len(t)));return a/a.std()
def play(at,x,g=1,p=0):
 i=int(at*F);d=mix[i:i+len(x)];d+=x[:len(d),None]*g*np.sqrt([1-p,1+p])
def tone(t,f):return np.sin(6.283185*np.cumsum(np.broadcast_to(f,t.shape))/F)
t=time(60);fade=np.clip(np.minimum(t-1,59-t)*.65,0,1)
for p in [-.94,.94]:
 play(0,fade*(noise(t,88,670)*.018+noise(t,3800,10000)*.008+noise(t,5850,6130)*.008*(1+np.sin(t*59+p*5)))*(.86+.18*np.sin(t*2+p)),1,p)
for i in range(85):
 u=r.uniform(2.8,57);p=r.uniform(-.89,.89);f=r.uniform(1750,4350)
 for j in range(r.integers(1,5)):
  t=time(.14);play(u+.185*j,tone(t,f*(1+.13*np.sin(t*32+j)+.028*np.sin(t*121)))*np.sin(22.43*t)**2,.022,p)
for u in list(np.arange(2.98,10.45,.525))+list(np.arange(16.58,18.8,.39))+list(np.arange(30.5,38.3,.51))+[41.4,41.81,49.3,49.8]:
 t=time(.48);play(u,(noise(t,50,179)*np.exp(-17*t)*.12+noise(t,520,6200)*(.45+.5*np.sin(t*121))*np.exp(-8*t)*.066),1,.3*np.cos(u*6))
for u in (10.74,16.54,22.39,32.35,37.3,39.13,41.71,48.75):
 t=time(.55);play(u,noise(t,300,4100)*np.sin(t*5.71)**2*(1+.6*np.sin(83*t)),.04)
from timing import battles,incoming
for n,u,k in incoming:
 t=time(.44);play(u,tone(t,440+390*t)*np.sin(t*7.14)*.043+noise(t,210,1800)*.04,-.99 if False else 1,(-1)**n*.54);play(u+.44,noise(t,80,1400)*np.exp(-24*t),.27 if k=="hit" else .17,.23)
for _,end,ang,times in battles:
 for u in times:
  t=time(.29);play(u,noise(t,520,6800)*.17*np.exp(-91*t)+tone(t,93+452*np.exp(-92*t))*.44*np.exp(-39*t)+noise(t,167,435)*.16*np.exp(-23*t),1,.14)
  play(u+.16,(noise(t,700,5400)*.12+tone(t,353+723*np.exp(-53*t))*.19)*np.exp(-23*t),1,ang)
 t=time(1.45);play(end,noise(t,44,260)*.18*np.exp(-6*t)+tone(t,56+182*np.exp(-11*t))*.29*np.exp(-6*t))
 for i in range(102):
  t=time(.091);play(end+.29+i*.013,tone(t,420+33*i+r.uniform(-270,290))*np.exp(-45*t),.053,r.uniform(-1,1))
for u in [0,54,56.62]:
 t=time(2.59);play(u,(noise(t,74,343)*.044+noise(t,1800,5000)*.023)*np.sin(t*1.21)**2+tone(t,46+68*np.exp(-7*t))*.21*np.exp(-2*t))
 for i in range(125):
  t=time(.064);play(u+.017*i,noise(t,631,9000)*np.exp(-80*t),.065,r.uniform(-1,1))
for i in [0,1]:
 t=time(.68);ir=noise(t,240,4600)*np.exp(-9*t);ir[:1610]=0;mix[:,i]+=fftconvolve(mix[:,i],ir)[:len(mix)]*.003
with wave.open('field.wav','wb') as w:
 w.setparams((2,2,F,0,'NONE',''));w.writeframes((np.tanh(mix*1.53)*31700).astype('<i2').tobytes())
