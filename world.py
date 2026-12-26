import moderngl as gl,numpy as np,cv2
from grove import land,path,names
class Jungle:
 def __init__(self,ctx,size):
  self.ctx=ctx;self.tex=ctx.texture(size,3);self.fbo=ctx.framebuffer([self.tex],ctx.depth_renderbuffer(size));self.tex.use(0)
  self.sun=ctx.depth_texture((6144,6144));self.sun.compare_func='<=';self.sun.repeat_x=self.sun.repeat_y=False
  self.shadow=ctx.framebuffer(depth_attachment=self.sun)
  pics=[cv2.imread(n+'.jpg')[:,:,::-1] for n in names+[n+'_n' for n in names[:-1]]];self.maps=ctx.texture_array((1024,1024,len(pics)),3,np.stack(pics));self.maps.build_mipmaps();self.maps.anisotropy=4
  self.program=p=ctx.program(vertex_shader=open('jungle.vert').read(),fragment_shader=open('jungle.frag').read());p['maps']=3;p['sun']=4
  data=np.load('grove.npz');self.vaos=[(i,ctx.vertex_array(p,[(ctx.buffer(data[f'v{i}']),'3f 2f 1f','point','uv','shade')],ctx.buffer(data[f'f{i}']))) for i in [0,2,3,4,5,6]]
  self.draw(0,0,0,0,0,0,1)
 def draw(self,t,walk,yaw,pitch,roll,bob,pre=0):
  ctx=self.ctx;p=self.program;f=self.shadow if pre else self.fbo;f.use();f.clear(.67,.81,.86,1.);ctx.enable(gl.DEPTH_TEST);p['passId']=pre
  if not pre:self.sun.use(4);self.maps.use(3)
  y=walk*3.08;x=path(y)+.046*np.sin(6*t);p['eye']=(x,y,1.68+bob+land(x,y));p['angle']=(yaw,pitch,roll);p['t']=t
  for i,v in self.vaos:p['kind']=i;v.render()
  ctx.disable(gl.DEPTH_TEST);self.tex.use(0)
