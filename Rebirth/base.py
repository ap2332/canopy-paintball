import bpy as b,numpy as np,os,sys,math
from mathutils import Vector as V
sys.path.insert(0,os.getcwd());from hd import names
b.ops.wm.read_factory_settings(use_empty=True);s=b.context.scene;s.render.fps=30;s.frame_end=1800;s.render.resolution_x=1920;s.render.resolution_y=1080;s.render.image_settings.file_format='PNG';s.render.image_settings.color_mode='RGB';s.view_settings.view_transform='AgX';s.view_settings.look='AgX - Medium High Contrast';s.render.engine='BLENDER_EEVEE';s.eevee.taa_render_samples=5
s.world=b.data.worlds.new('Monsoon • skylight');s.world.use_nodes=True;bg=s.world.node_tree.nodes['Background'];bg.inputs[0].default_value=(.59,.76,.98,1);bg.inputs[1].default_value=.82
b.ops.object.light_add(type='SUN',rotation=V((.54,-.53,-1)).to_track_quat('-Z','Y').to_euler());sun=b.context.object;sun.data.energy=6;sun.data.angle=.096;sun.data.color=(1,.91,.72)
b.ops.object.camera_add();cam=s.camera=b.context.object;cam.data.lens=16.4;cam.data.clip_start=.027;cam.rotation_mode='ZXY';cam.location=(-.65,10.6,1.56);cam.rotation_euler=(1.51,0,-.01)
def mat(name):
 m=b.data.materials.new(name);m.use_nodes=True;nt=m.node_tree;return m,nt.nodes.new,nt.links.new,nt.nodes['Principled BSDF']
def image(file,raw=False):
 n=new('ShaderNodeTexImage');im=n.image=b.data.images.load(os.path.abspath(file),check_existing=True);im.colorspace_settings.name='Non-Color' if raw else 'sRGB';return n.outputs[0]
M={}
for i,idx in [(0,1),(2,0),(3,2),(4,3),(5,-1),(6,-2),(9,4)]:
 m,new,link,p=mat(('Fern' if i==5 else 'Heliconia' if i==6 else names[idx]));M[i]=m
 if idx>=0:
  def tex(k):return image(names[idx]+'_'+k+'.jpg',k!='Diffuse')
  col=tex('Diffuse');n=new('ShaderNodeNormalMap');link(tex('nor_gl'),n.inputs['Color']);n.inputs[0].default_value=.83
  rough=new('ShaderNodeMath');rough.operation='MULTIPLY';link(tex('Rough'),rough.inputs[0]);rough.inputs[1].default_value=.69 if i==0 else .91;link(rough.outputs[0],p.inputs['Roughness'])
  bump=new('ShaderNodeBump');link(n.outputs[0],bump.inputs['Normal']);link(tex('Displacement'),bump.inputs['Height']);bump.inputs['Strength'].default_value=.46;bump.inputs['Distance'].default_value=.022;link(bump.outputs[0],p.inputs['Normal'])
 else:
  col=image('../fern_02.jpg' if i==5 else 'blade.png');bump=new('ShaderNodeBump');link(col if i==5 else image('ridge.png',True),bump.inputs['Height']);bump.inputs['Strength'].default_value=.44;bump.inputs['Distance'].default_value=.0024;link(bump.outputs[0],p.inputs['Normal']);p.inputs['Roughness'].default_value=.42;link(col,p.inputs['Emission Color']);p.inputs['Emission Strength'].default_value=.095
 link(col,p.inputs[0]);print('Material',m.name,flush=True)
D=np.load('grove.npz');co=b.data.collections.new('02 • Rainforest | physical meshes');s.collection.children.link(co)
for i,name in [(0,'Trail'),(2,'Rain trees'),(3,'Moss boulders'),(4,'Buttress roots & vines'),(5,'Ferns'),(6,'Broadleaf canopy'),(7,'HERO • shelter bole'),(8,'Shelter log')]:
 v=D['v'+str(i)];f=D['f'+str(i)];me=b.data.meshes.new(name);me.vertices.add(len(v));me.vertices.foreach_set('co',v[:,:3].copy().ravel());me.loops.add(f.size);me.loops.foreach_set('vertex_index',f.ravel());me.polygons.add(len(f));me.polygons.foreach_set('loop_start',np.arange(0,f.size,3,dtype='i4'));me.update(calc_edges=True);me.polygons.foreach_set('use_smooth',np.ones(len(f),dtype=bool))
 uv=me.uv_layers.new();a=v[f.ravel(),3:5];
 if i==5:a[:,1]=1-a[:,1]
 uv.data.foreach_set('uv',a.ravel());ob=b.data.objects.new(name,me);co.objects.link(ob);me.materials.append(M[2 if i in [7,8] else i]);
 if i==0:
  me.materials.append(M[9]);x,y=v[f[:,0],:2].T;me.polygons.foreach_set('material_index',np.int32(abs(x-.42*np.sin(y*.7))>1.43+.21*np.sin(3*y)+.11*np.cos(8*y)))
 print(name,len(f),flush=True)
s.render.filepath='//frames/';b.ops.wm.save_as_mainfile(filepath=os.path.abspath('forest.blend'),compress=False)
