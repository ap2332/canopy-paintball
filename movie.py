import moderngl as gl,numpy as np,cv2,subprocess,sys,random
from math import *
ctx=gl.create_standalone_context();size=(1920,1080)
base=ctx.texture(size,3);base.repeat_x=base.repeat_y=False
scene=ctx.framebuffer([base],ctx.depth_renderbuffer(size));out=ctx.simple_framebuffer(size,components=3)
shader=ctx.program(vertex_shader='''#version 330
void main(){gl_Position=vec4(gl_VertexID==1?3:-1,gl_VertexID==2?3:-1,0,1);}''',fragment_shader=open('field.frag').read())
quad=ctx.vertex_array(shader,[])
def tex(name,i):
 im=cv2.imread(name,-1);im=cv2.cvtColor(im,cv2.COLOR_BGRA2RGBA if i else cv2.COLOR_BGR2RGB);h,w,n=im.shape
 a=ctx.texture((w,h),n,im);a.build_mipmaps();a.filter=gl.LINEAR_MIPMAP_LINEAR,gl.LINEAR;a.use(i);return a
from world import Jungle
forest=Jungle(ctx,size);gun=tex('marker.png',1);shader['gear']=1;shader['layer']=2
cube=ctx.program(vertex_shader='''#version 330
in vec3 pos,col;in vec4 prm;out vec3 color;
void main(){int f=gl_VertexID/6,i=gl_VertexID%6;
 vec2 v=vec2(i==1||i==2||i==4?1:-1,i==2||i==4||i==5?1:-1);vec3 d=vec3(v,f%2==0?-1:1);if(f>=4)d=d.zxy;else if(f>=2)d=d.yzx;
 float a=prm.y,b=prm.z;d.z*=prm.w;d.xz=mat2(cos(a),sin(a),-sin(a),cos(a))*d.xz;d.xy=mat2(cos(b),sin(b),-sin(b),cos(b))*d.xy;
 gl_Position=vec4((pos.xy+d.xy*prm.x*.5)/vec2(960,540)-1.,(pos.z+d.z*prm.x*.5)/2000.,1.);
 color=col*(f<2?(f==0?1.:.7):f<4?.68:.49)*(1.-.052*v.y)+.055*(1.-v.y); }''',fragment_shader='''#version 330
in vec3 color;out vec4 frag;void main(){frag=vec4(color,1);}''')
buf=ctx.buffer(reserve=4000000);vao=ctx.vertex_array(cube,[(buf,'3f 3f 4f /i','pos','col','prm')]);R=random.Random(10);rand=R.random
def smooth(x):x=min(1,max(0,x));return x*x*(3-2*x)
def lerp(t,points):return points[0][1]+sum((d-b)*smooth((t-a)/(c-a)) for (a,b),(c,d) in zip(points,points[1:]))
def rgb(c):return tuple(i/255 for i in bytes.fromhex(c))
red=rgb('ff1930');cyan=rgb('35daff');dark=rgb('100e22')
def dot(x,y,s,c,z=0,a=.14,b=0,h=.48):
 if s>.45:items.append((x,y,z,*c,s,a,b,h))
font=dict(zip('-0123KO.YUWIN ',['0000f00','6999996','2622227','e11688f','e16111e','99acaa9','6999996','0000033','9996222','9999996','9999ff9','7222227','9ddbb99','0000000']))
def text(msg,x,y,s,c,tau=0):
 for j,ch in enumerate(msg):
  for k,row in enumerate(font[ch]):
   for i in range(4):
    if int(row,16)&(8>>i):
     X=x+(j*5+i-len(msg)*2.5+1)*s;Y=y+(k-3)*s;v=(j*17+i*23+k*13)%19/19
     if tau>0:Y-=tau**2*(160+920*v);X+=tau*(X-x)*.43
     else:dot(X+.1*s,Y+.21*s,s*1.39,dark,-580,0)
     dot(X,Y,s*(1.01-smooth(tau-v*.37)),cyan if tau>0 else c,-700,0,0,.2)
# Mirror each half of a sprite. Each nonempty cell makes one cuboid.
patterns=['''   k      
   kLk    
  kLmmkkkk
  kmBmLLLL
  kBBmmmmm
 kBkkkkkkk
 kBkwwkkkk
kkmkwwwwkk
kmBkkkkkkk
kBmBBkwwkw
kkBBmmkkkk
  kkBBmmmm
  kLkkBBBB
  kmBkkkkk
  kkk     ''','''k         
kmk       
kLmk   kkk
kLLmkkkLLL
 kmmBkmLmm
  kBBkmmmm
 kLmmkwwkB
kLmmBkwkkB
 kkBBkwwkB
   kkmBBBm
   kmkBmmm
  kBk kkkk
  kk   kLk''','''        kk
     kkkLL
   kkLLLmm
  kLLmmmmB
 kmBkkkkkk
 kmkwwwwkk
kLmkwwkkww
kLmkwwkkww
kLmkwwwwkk
 kmBkkkkkk
 kBmBBBBmm
kmmkkmmmmm
kmk kmkBkk
kk kLmk kB
   kkk  kk''']
creatures=[]
for pat,pal in zip(patterns,['fff76c ff7f18 b31e45','fff4ac ef3696 66129f','fcff7c 93de0c 117c69']):
 colors=dict(zip('kwLmB',[dark,rgb('fffcea'),*map(rgb,pal.split())]));pixels=[]
 for j,row in enumerate(pat.splitlines()):
  for i,c in enumerate(row+row[::-1]):
   if c!=' ':pixels.append((i-9.5,j-7,colors[c],rand(),rand()))
 creatures.append(pixels)
battles=[(7.12,15.15,-.12,[10.03,10.36,10.69,11.7,12.01,12.34,13.33,13.59,14.56,14.95]),(19.23,22.03,.43,[20.37,20.67,21.04,21.47,21.83]),(20.92,25.25,-.32,[22.88,23.07,23.33,23.65,24.39,24.72,25.05])]
shots=[v for *_,times in battles for v in times]
def direction(t):return lerp(t,[(0,0),(3,0),(4.55,-.29),(6.5,.33),(7.63,.28),(8.25,-.22),(8.83,-.09),(11,-.14),(12.8,-.05),(14.3,-.15),(16.9,-.1),(19.15,.21),(19.8,.16),(20.27,.48),(22.29,.4),(22.84,-.39),(23,-.27),(25,-.33),(26.54,0),(30,0)])
def frame(t):
 global items
 items=[];R.seed(91);move=smooth((t-2.6)*1.7)*(1-smooth((t-8.1)*1.4))+smooth(t-16.75)*(1-smooth(t-19.78));gain=smooth(t-1)*(1-smooth(t-27));walk=lerp(t,[(0,0),(2.6,0),(8.8,2.7),(16.7,2.87),(20.6,4.54),(26,4.8)])
 kick=sum(exp(-17*(t-v)) for v in shots if v<=t);aim=sum(smooth((t-a-.32)*1.5)*(1-smooth((t-b)*1.39)) for a,b,*_ in battles);aim=min(1,aim)
 pan=direction(t)-direction(t-.083);yaw=direction(t)+gain*(.014*sin(t*5.4)+.003*sin(t*27)+.02*move*sin(t*6));pitch=.217+gain*(.018*sin(t*3.1)+.004*cos(19*t)+.026*move*sin(12*t)-.082*aim)-kick*.026;roll=gain*(.018*sin(t*3.5)+.026*move*cos(6*t)+.005*sin(t*22))+pan*.39+.016*kick
 bob=.054*move*sin(t*12)+.011*sin(t*5)*gain;ev=.99+.055*sin(t*2)+.2*abs(pan)
 if not hasattr(frame,"route"):frame.route=[]
 frame.route.append((t,walk,yaw,pitch,roll,bob))
 forest.draw(t,walk,yaw,pitch,roll,bob)
 scene.use();scene.clear();ctx.disable(gl.DEPTH_TEST);shader['post']=0
 for k in 't yaw pitch roll bob kick aim pan ev'.split():shader[k]=float(locals()[k])
 quad.render(vertices=3)
 for i in range(130):
  x=(rand()*2500-yaw*820+t*13)%2500-250;y=(rand()*1400-t*26)%1400-160;dot(x,y,rand()*3*gain,(.86,.89,.74),840)
 for n,(start,end,ang,times) in enumerate(battles):
  if not start<=t<end+2.6:continue
  u=t-start;age=t-end;entry=smooth(u*1.32);a=ang+.049*sin(min(t,end)*3.22)+(.68 if n==1 else -.68)*(1-entry)-yaw
  x=960+760*tan(a);y=430+pitch*740+33*sin(5*min(t,end))+bob*140+roll*(x-960)+320*(1-entry)-215*sin(pi*entry);s=(14+5*entry+2*sin(min(t,end)*2.6))*(.55+.45*entry)
  hit=sum(exp(-12*(t-v-.125)) for v in times if t>=v+.125);s*=1-.103*hit;y-=hit*33
  b=.11*sin(5*min(t,end))+.22*hit+.62*(1-entry);turn=.36*sin(min(t,end)*3)+.68*(1-entry)
  for i,j,c,v,w in creatures[n]:
   X=x+s*(i*cos(turn)*cos(b)-j*sin(b));Y=y+s*(j*cos(b)+i*sin(b));z=i*s*sin(turn)
   if age<0:dot(X,Y,s*.968,tuple(p+hit*.28 for p in c),z,turn,b)
   else:
    d=max(0,age-.26*v);X+=(w-.5)*420*min(.63,d)+38*sin(d*5+v*77)*d;Y+=min(.34,d)*(v-.55)*636-max(0,d-.32)**1.7*(190+v*330);k=1-smooth((d-1.07-w*.5)*1.68)
    dot(X,Y,s*(1-.59*smooth(d*2))*k,red if d<.31+w*.18 else (.12,.43+.55*w,1),z,d*3,d*4)
    if d>.64:
     for f in range(1,4):dot(X,Y+f*13,6*k/f,cyan,z+10)
  if 0<=age<1.99:text('K.O.',x,max(173,y-223),26*(.25+.75*smooth(age*10)+.19*sin(age*16)*exp(-age*4)),red,max(0,age-.83))
  for l,v in enumerate(times):
   d=t-v;X=x+78*sin(l*51);Y=y+53*cos(l*21);paint=[rgb('ff41b3'),rgb('ffda0e'),cyan][l%3]
   if 0<=d<.13:
    for f in range(6):
     h=max(0,d/.13-.014*f);dot(936+(X-936)*h,737+(Y-737)*h,17-1.9*f,paint,-336)
   d-=.13
   if 0<=d<.72:
    for i in range(56):
     A=rand()*6.28;radius=rand()*315*(1-exp(-6*d));dot(X+cos(A)*radius,Y+sin(A)*radius+366*d*d,rand()*19*(1-d/.72),paint if i%3 else red,-339,d*8,A)
    if age<.21:text(['-10','-20','-10','-30'][l%4],x+(-1)**l*219,y-64-185*sin(d*3.2),12*(1+.33*exp(-7*d))*(1-smooth((d-.51)*5)),red)
 if 26<=t<28.93:
  d=t-26;text('YOU WIN',960,485,36*(smooth(d*5)+.2*sin(15*d)*exp(-3*d)),rgb('fff68b'),max(0,d-1.51))
 if items:
  buf.write(np.array(items,'f4'));ctx.enable(gl.DEPTH_TEST);vao.render(vertices=36,instances=len(items));ctx.disable(gl.DEPTH_TEST)
 out.use();base.use(2);shader['post']=1;quad.render(vertices=3);return out.read(components=3)
if len(sys.argv)>1:
 for t in sys.argv[1:]:cv2.imwrite('test'+t+'.jpg',cv2.resize(np.frombuffer(frame(float(t)),np.uint8).reshape(1080,1920,3)[:,:,::-1],(960,540)))
else:
 p=subprocess.Popen('ffmpeg -loglevel error -y -f rawvideo -pix_fmt rgb24 -s 1920x1080 -r 30 -i - -c:v h264_nvenc -preset p5 -rc constqp -qp 16 -pix_fmt yuv420p film.mp4'.split(),stdin=subprocess.PIPE)
 for i in range(900):
  p.stdin.write(frame(i/30))
  if i%60==0:print(i,flush=True)
 p.stdin.close();assert p.wait()==0
 np.save("route.npy",frame.route)
