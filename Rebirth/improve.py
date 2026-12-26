import bpy as b,sys,os,math,numpy as np
from mathutils import Vector as V
s=b.context.scene;cam=s.camera;s.view_settings.exposure=.3;bg=s.world.node_tree.nodes['Background'];bg.inputs[1].default_value=.34;bg.inputs[0].default_value=(.56,.75,.82,1)
# Contact shading in crevices and between overlapping leaves.
for m in b.data.materials:
 if not m.use_nodes:continue
 nt=m.node_tree;p=nt.nodes.get('Principled BSDF');
 if p is None or not p.inputs[0].links:continue
 src=p.inputs[0].links[0].from_socket;ao=nt.nodes.new('ShaderNodeAmbientOcclusion');ao.inputs['Distance'].default_value=.79;ao.samples=5;mix=nt.nodes.new('ShaderNodeMixRGB');mix.blend_type='MULTIPLY';mix.inputs[0].default_value=.84;nt.links.new(src,mix.inputs[1]);nt.links.new(ao.outputs[0],mix.inputs[2]);nt.links.new(mix.outputs[0],p.inputs[0]);p.inputs['Emission Strength'].default_value=.022
# Thin the overhead canopy to let sun reach the trail. Shift exposed roots into bole.
me=b.data.objects['Broadleaf canopy'].data;v=np.empty(len(me.vertices)*3,'f4');me.vertices.foreach_get('co',v);p=v.reshape(-1,3);a=(p[:,2]>4.3);p[a,2]+=(p[a,2]-4.3)*.24;me.vertices.foreach_set('co',v);me.update()
for y in [4,8,14.6,19,25.9,31]:
 b.ops.object.light_add(type='SPOT',location=(-2.1,y+1,5.3));o=b.context.object;o.name='Light gap';o.rotation_euler=V((2.3,-1,-5.3)).to_track_quat('-Z','Y').to_euler();o.data.spot_size=1.08;o.data.spot_blend=.68;o.data.energy=1750;o.data.shadow_soft_size=.26;o.data.color=(1,.89,.61)
s.eevee.taa_render_samples=3
