import bpy as b,os,json
from mathutils import Vector as V
s=b.context.scene;layer=s.view_layers[0];assert len(s.view_layers)==1
items=[o for o in s.objects if o.name.startswith(('-10','-20','-30','K.O.','YOU WIN'))];assert len(items)==25 and all(o.name in layer.objects and o.type=='MESH' and not o.parent and not o.show_in_front for o in items)
assert all(o in layer.objects for o in ['Ember','Moth','Lime','HERO • shelter bole','Trail','Shelter log']);print('Layer',layer.name,len(items),'labels',len(layer.objects),'objects');print('images',len(b.data.images),[i.name for i in b.data.images if i.source=='FILE' and not i.packed_file]);print('Audio',[(a.name,a.packed_file is not None) for a in b.data.sounds]);
s.frame_set(749);P=s.camera.matrix_world.translation;tree=b.data.objects['HERO • shelter bole'];target=next(o for o in items if o.scale.x>.02);Q=target.matrix_world.translation
for eye in (P,V((.74,10.63,1.24))):
 hit,xyz,*_=tree.ray_cast(eye,(Q-eye).normalized(),distance=(Q-eye).length);print('eye',tuple(eye),'occluded',hit,target.name)
for fr in (749,837,1658):
 s.frame_set(fr);print(fr,[(o.name,tuple(round(x,2) for x in o.dimensions)) for o in items if o.scale.x>.01]);
