import os,sys,bpy as b,numpy as np
sys.path.insert(0,os.getcwd())
from grove import land,path,names
from mathutils import Euler,Vector
from math import pi,sin
b.ops.wm.read_factory_settings(use_empty=True);s=b.context.scene;s.frame_end=900;s.render.fps=30;s.render.resolution_x=1920;s.render.resolution_y=1080
s.world=b.data.worlds.new('Sky');s.world.color=(.32,.44,.51)
D=np.load('grove.npz')
for m,name in [(0,'Trail'),(2,'Trees'),(3,'Boulders'),(4,'Roots and lianas'),(5,'Ferns'),(6,'Broadleaf canopy')]:
 v=D['v'+str(m)];f=D['f'+str(m)];me=b.data.meshes.new(name);me.vertices.add(len(v));me.vertices.foreach_set('co',v[:,:3].copy().ravel());me.loops.add(f.size);me.loops.foreach_set('vertex_index',f.ravel());me.polygons.add(len(f));me.polygons.foreach_set('loop_start',np.arange(0,f.size,3,dtype='i4'));me.update(calc_edges=True)
 uv=me.uv_layers.new();a=v[f.ravel(),3:5];a[:,1]=1.-a[:,1];uv.data.foreach_set('uv',a.ravel());ob=b.data.objects.new(name,me);s.collection.objects.link(ob)
 mat=b.data.materials.new(name);mat.use_nodes=True;mat.diffuse_color=[(.21,.14,.075,1),None,(.095,.064,.031,1),(.133,.146,.084,1),(.082,.105,.03,1),(.055,.18,.034,1),(.036,.14,.029,1)][m];me.materials.append(mat);nt=mat.node_tree;p=nt.nodes['Principled BSDF'];p.inputs[0].default_value=mat.diffuse_color
 if m<6:
  n=nt.nodes.new('ShaderNodeTexImage');file=names[m]+'.jpg';n.image=b.data.images.load(os.path.abspath(file));n.image.pack();n.image.filepath='//'+file;nt.links.new(n.outputs[0],p.inputs[0]);n.location=(-450,300)
 print(name,len(me.polygons),flush=True)
b.ops.object.light_add(type='SUN',rotation=Vector((.58,-.37,-1)).to_track_quat('-Z','Y').to_euler());b.context.object.data.energy=6;b.context.object.data.angle=.08
b.ops.object.camera_add();cam=s.camera=b.context.object;cam.data.lens=15.3;cam.data.clip_start=.055;cam.rotation_mode='ZXY'
for i,(t,w,yaw,pitch,roll,bob) in enumerate(np.load('route.npy')):
 y=w*3.08;x=path(y)+.046*sin(6*t);cam.location=(x,y,land(x,y)+1.68+bob);cam.rotation_euler=(pi/2-pitch,roll,-yaw);cam.keyframe_insert('location',frame=i+1);cam.keyframe_insert('rotation_euler',frame=i+1)
s.frame_set(146)
for area in b.context.screen.areas:
 if area.type=='VIEW_3D':
  a=area.spaces.active;a.region_3d.view_perspective='CAMERA';a.shading.color_type='MATERIAL';a.shading.show_cavity=True;a.overlay.show_overlays=False;a.region_3d.view_camera_zoom=12
b.ops.wm.save_as_mainfile(filepath=os.path.abspath('Rainforest.blend'),compress=True)
