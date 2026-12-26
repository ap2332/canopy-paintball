import bpy as b,sys,os,math,random,numpy as np
from mathutils import Vector as V,Euler
sys.path.insert(0,os.getcwd());from timing import *
from sprites import patterns,font
exec(open('improve.py').read())
R=random.Random(285);U=R.uniform;vec=V
s=b.context.scene;cam=s.camera;cam.name='Bodycam | continuous take';s.render.fps=30;s.frame_end=1800;s.render.filepath='//frames/';s.render.image_settings.file_format='PNG';s.render.image_settings.compression=12;s.eevee.taa_render_samples=6
s.render.use_file_extension=True;s.render.use_overwrite=False;s.render.use_placeholder=False
# Close the aerial ends of large roots by sinking upper vertices into the parent boles.
roots=b.data.objects['Buttress roots & vines'].data
# Dense trunk skirts provide a continuous contact surface.
for m in ['Heliconia','Fern']:
 p=b.data.materials[m].node_tree.nodes['Principled BSDF'];p.inputs['Roughness'].default_value=.51
# Grounded lighting: environmental fill, physical lamp and wet puddles.
def col(name):
 global group
 group=b.data.collections.new(name);s.collection.children.link(group)
def obj3(name,data=None,parent=None):
 o=b.data.objects.new(name,data);group.objects.link(o);o.parent=parent
 if data is None:o.empty_display_size=.12
 return o
def key(o,t,**kwargs):
 for k,val in kwargs.items():setattr(o,k,val);o.keyframe_insert(k,frame=1+round(30*t))
def scl(o,t,f):key(o,t,scale=(f,)*3)
def flash(o,t,d):scl(o,t-.034,0);scl(o,t,1);scl(o,t+d,1);scl(o,t+d+.034,0)
def color(h):return tuple((i/255)**2.2 for i in bytes.fromhex(h))
def material(name,h,em=0,rough=.33):
 m=b.data.materials.new(name);m.use_nodes=True;m.diffuse_color=(*color(h),1);p=m.node_tree.nodes['Principled BSDF'];p.inputs[0].default_value=m.diffuse_color;p.inputs['Roughness'].default_value=rough;p.inputs['Emission Color'].default_value=m.diffuse_color;p.inputs['Emission Strength'].default_value=em;return m
def mesh(name,v,f,mats,idx=None):
 me=b.data.meshes.new(name);me.from_pydata(v,[],f);me.update()
 for m in mats:me.materials.append(m)
 if idx is not None:me.polygons.foreach_set('material_index',np.array(idx,'i4'))
 return me
col('05 • Operator and marker')
player=obj3('Operator | body');cam.parent=player;cam.location=(0,0,0);cam.rotation_euler=(pi/2,0,0);player.rotation_mode='ZXY';gun=obj3('Marker | inertial grip',parent=player)
# Editable skeleton for body sway and the hand grips
rig=obj3('First person armature',b.data.armatures.new('Shoulder chain'),gun);b.context.view_layer.objects.active=rig;rig.select_set(True);b.ops.object.mode_set(mode='EDIT')
for side,y in [(-1,.645),(1,.45)]:
 p=V((.236-.193*y+side*.045,y,-.192));q=V((side*.42,.19,-.393));bone=rig.data.edit_bones.new('Forearm.'+('L' if side<0 else 'R'));bone.head=q;bone.tail=p
 hand=rig.data.edit_bones.new('Hand.'+('L' if side<0 else 'R'));hand.head=p;hand.tail=p+V((0,.09,.028));hand.parent=bone;hand.use_connect=True
b.ops.object.mode_set(mode='OBJECT');rig.select_set(False);before=set(b.data.objects)
exec(open('equipment.py').read())
# Knurling, feed tube fasteners, safety and glove seams
for i in range(20):
 y=.507+i*.006;rod((x(y)-.027,y,-.149),(x(y)-.027,y,-.124),.003,alloy,r=.001)
for y in [.449,.493,.641,.672]:
 rod((x(y)-.035,y,-.143),(x(y)-.029,y,-.143),.01,alloy,r=.0006);rod((x(y)-.036,y,-.143),(x(y)-.034,y,-.143),.004,black)
for j in range(16):
 y=.46+.008*j;obj((.148-.19*(y-.46),y,-.057),(.006,.004,.021),black,r=.001)
for y in [.46,.636]:
 for i in range(8):obj((x(y)+(.064 if y<.5 else -.066),y-.026+.007*i,-.148),(.004,.004,.004),glove,'ball')
rod((.17,.39,-.22),(.226,.098,-.235),.083,alloy);rod((.186,.302,-.231),(.229,.04,-.238),.113,black)
for o in set(b.data.objects)-before:
 for c in list(o.users_collection):c.objects.unlink(o)
 group.objects.link(o);o.parent=gun;o.name='Marker • '+o.data.materials[0].name
 if o.data.materials[0] in [cloth,glove] or o.location.z<-.18 and o.dimensions.x<.14:
  side='L' if o.location.y>.542 or o.location.x<.088 else 'R';name=('Forearm.' if o.data.materials[0]==cloth else 'Hand.')+side
  m=o.matrix_basis.copy();o.parent=rig;o.parent_type='BONE';o.parent_bone=name;o.matrix_parent_inverse=(rig.data.bones[name].matrix_local @ __import__('mathutils').Matrix.Translation((0,rig.data.bones[name].length,0))).inverted();o.matrix_basis=m
for m in [cloth,glove,black,alloy]:
 nt=m.node_tree;noise=nt.nodes.get('Noise Texture');noise.inputs['Scale'].default_value=155 if m==cloth else 230;noise.inputs['Detail'].default_value=4
 if m in [cloth,glove]:
  p=nt.nodes['Principled BSDF'];wave=nt.nodes.new('ShaderNodeTexWave');wave.inputs['Scale'].default_value=81;wave.inputs['Distortion'].default_value=4;mix=nt.nodes.new('ShaderNodeMixRGB');nt.links.new(noise.outputs[0],mix.inputs[1]);nt.links.new(wave.outputs[0],mix.inputs[2]);nt.links.new(mix.outputs[0],nt.nodes.get('Bump').inputs['Height']);p.inputs['Sheen Weight'].default_value=.25
# Explicit per-frame camera and weapon motion tracks
for i in range(1800):
 t=i/30;pos,rot,a,k,w=pose(t);key(player,t,location=pos,rotation_euler=(rot[0]-pi/2,rot[1],rot[2]));lag=pose(max(0,t-.078))[1][2]-rot[2];retract=max(0,1-abs(pos[0]-.77)/.92)*smooth((t-16.4)*2)*(1-smooth((t-24)*2));low=min(0,a)
 key(gun,t,location=(.012*sin(6*t)-.049*a,-.07*k-.275*retract,-.169+.067*a+.008*sin(12*t)+.016*k+low*.25),rotation_euler=(.028*a+.047*k-.59*retract,.034*cos(6*t)+retract*.61,lag-.012*sin(6*t)+.05*retract))
for name in ['Hand.L','Forearm.L']:
 bone=rig.pose.bones[name];bone.rotation_mode='XYZ'
 for t,f in [(0,0),(32.1,0),(32.69,1),(33.13,.85),(33.76,0)]:key(bone,t,rotation_euler=(.16*f,0,.41*f))
# World-space mosaics and labels, no billboard overlays
col('07 • Single-layer creatures');red=material('KO • coral','ff1025',1.28);blue=material('Data • cyan','18dfff',3);gold=material('Victory','ffe997',3.2);ink=material('Outline','1c102b',.12);paints=[material('Paint '+h,h,.45,.19) for h in ['ff3d93','ffbc16','19bdfa','92fa31']]
CV=[(i,j,k) for i in (-1,1) for j in (-1,1) for k in (-1,1)];CF=[(0,1,3,2),(4,6,7,5),(0,4,5,1),(2,3,7,6),(1,5,7,3),(0,2,6,4)]
def blocks(name,points,palette,width=.96,depth=.77):
 vs=[];fs=[];ids=[]
 for x,y,z,m in points:
  q=len(vs);vs.extend([(x+i*width*.5,y+j*depth*.5,z+k*width*.5) for i,j,k in CV]);fs.extend([tuple(q+i for i in f) for f in CF]);ids.extend([m]*6)
 return mesh(name,vs,fs,palette,ids)
units={}
def box(m):
 if m not in units:units[m]=blocks('Voxel • '+m.name,[(0,0,0,0)],[m])
 return units[m]
def motion(n,t):
 start,end,ang,ts=battles[n];t=min(t,end);u=t-start;f=smooth(u/2.19);hit=sum(exp(-13*(t-v-.16)) for v in ts if t>=v+.16)
 x=[-.62-1.61*(1-f),1.62+1.49*(1-f),-1.73-1.22*(1-f)+.69*smooth((t-49)/3)][n]+.29*sin(t*2.94);y=[15.12+.36*cos(t*2.11),26.1+.55*sin(t*2),26.64-2.64*smooth((t-49)/3)][n]+.13*hit;z=[1.23,1.62,1.27][n]+.16*sin(4.41*t)-.84*(1-f)+.75*sin(pi*f)+.15*hit
 return V((x,y,z))
def label(msg,pos,unit,t,d,m,shift=0):
 pts=[]
 for j,ch in enumerate(msg):
  for k,row in enumerate(font[ch]):
   for i in range(4):
    if int(row,16)&(8>>i):
     x=j*5+i-len(msg)*2.5+1;pts+=[(x,0,3-k,0),(x+.18,.44,2.75-k,1)]
 o=obj3(msg,blocks(msg,pts,[m,ink],1,.39));o.location=pos;o.rotation_euler.z=-atan2(pos.x-pose(t)[0][0],pos.y-pose(t)[0][1]);key(o,t,location=pos);key(o,t+d,location=pos+V((shift,0,.38 if shift else .095)))
 for a,f in [(0,0),(.12,1.17),(.26,1),(.78,1),(1,0)]:scl(o,t+d*a,unit*f)
for n,(start,end,ang,times) in enumerate(battles):
 palette=[ink,material('Ivory','fff9ff',.55)]+[material(h,h,.32) for h in ['fff76c ff7f18 b31e45','fff4ac ef3696 66129f','fcff7c 93de0c 117c69'][n].split()];unit=[.094,.095,.113][n];points=[(i-9.5,0,7-j,'kwLmB'.index(c)) for j,row in enumerate(patterns[n].splitlines()) for i,c in enumerate(row+row[::-1]) if c!=' '];o=obj3(['Ember','Moth','Lime'][n],blocks('Single layer',points,palette));be=o.modifiers.new('Glazed edges','BEVEL');be.width=.046;be.segments=3
 for i in range(int(start*30),int(end*30)+2,2):
  t=i/30;p=motion(n,t);key(o,t,location=p,rotation_euler=(.11*cos(3*t),.092*sin(4*t),-atan2(p.x-pose(t)[0][0],p.y-pose(t)[0][1])+.28*sin(3*t)))
 for t,v in [(start-.05,0),(start+.36,unit),(end-.06,unit),(end,0)]:scl(o,t,v)
 P=motion(n,end);label('K.O.',P+V((0,-.29,1.05)),.107,end,1.29,red)
 for x,_,z,_ in points:
  p=P+V((x*unit,0,z*unit));v=V((U(-.55,.55),U(-.64,.64),U(-.51,.55)));j=end+U(.28,.62);q=p+v;A=obj3('Break',box(red));key(A,end,location=p);key(A,j,location=q,rotation_euler=v*6);scl(A,end-.034,0);scl(A,end,unit);scl(A,j,.047);scl(A,j+.034,0);A=obj3('Upload',box(blue));key(A,j,location=q);key(A,j+1.39,location=q+V((U(-.29,.29),0,U(1.6,5.71))));scl(A,j-.034,0);scl(A,j,.074);scl(A,j+.86,.048);scl(A,j+1.39,0)
 for i,t in enumerate(times):label(['-10','-20','-30'][i%3],motion(n,t+.16)+V(((-1)**i*.75,-.28,.61)),.065,t+.16,.68,red,.31*(-1)**i)
label('YOU WIN',V((-.39,23.59,1.78)),.103,54.02,2.58,gold)
print('ACTORS READY',flush=True)
exec(open('fx.py').read());exec(open('lifecycle.py').read());s.frame_set(769)
for area in b.context.screen.areas:
 if area.type=='VIEW_3D':
  a=area.spaces.active;a.region_3d.view_perspective='CAMERA';a.shading.color_type='MATERIAL';a.overlay.show_overlays=False
