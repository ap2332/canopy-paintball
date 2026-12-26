col('01 • White lattice and lifecycle');white=material('Grid • porcelain','ffffff',2.45);white.node_tree.nodes['Principled BSDF'].inputs[0].default_value=(0,0,0,1)
v=[];f=[]
for i in range(-45,55):
 for swap in (0,1):
  q=len(v)
  for x,y in [(-.014,-48),(.014,-48),(.014,59),(-.014,59)]:v.append((y,x+i,-.19) if swap else (x+i,y,-.19))
  f.append((q,q+1,q+2,q+3))
net=obj3('White grid • 1m',mesh('Lattice',v,f,[white]));scl(net,1.96,1);scl(net,2.9,0);scl(net,56.1,0);scl(net,56.91,1)
for t,e in [(0,.004),(.74,.004),(2.62,.34),(56.8,.34),(59.1,.004)]:bg.inputs[1].default_value=e;bg.inputs[1].keyframe_insert('default_value',frame=1+round(30*t))
# Three-dimensional moving envelope. Quantize object positions in space, not camera pixels.
for j,o in enumerate(b.data.collections['02 • Rainforest | physical meshes'].objects):
 g=b.data.node_groups.new('Deployment • '+o.name,'GeometryNodeTree');g.interface.new_socket(name='Geometry',in_out='INPUT',socket_type='NodeSocketGeometry');g.interface.new_socket(name='Geometry',in_out='OUTPUT',socket_type='NodeSocketGeometry');new=g.nodes.new;link=g.links.new
 def mathnode(op,a,c):
  n=new('ShaderNodeMath');n.operation=op;link(a,n.inputs[0]);
  if type(c) in [float,int]:n.inputs[1].default_value=c
  else:link(c,n.inputs[1])
  return n.outputs[0]
 source=new('NodeGroupInput');sink=new('NodeGroupOutput');pos=new('GeometryNodeInputPosition');Q=new('ShaderNodeVectorMath');Q.operation='SNAP';link(pos.outputs[0],Q.inputs[0]);Q.inputs[1].default_value=(.38,.38,.29);axis=new('ShaderNodeSeparateXYZ');link(Q.outputs[0],axis.inputs[0]);dist=new('ShaderNodeVectorMath');dist.operation='DISTANCE';link(Q.outputs[0],dist.inputs[0]);at=dist.inputs[1];at.default_value=(0,0,0);at.keyframe_insert('default_value',frame=93);at.default_value=(-.56,20.42,0);at.keyframe_insert('default_value',frame=1675)
 threshold=mathnode('ADD',dist.outputs['Value'],mathnode('MULTIPLY',axis.outputs['Z'],1.35));amount=new('ShaderNodeValue').outputs[0];begin=[.4,.88,.66,.84,1.16,1.21,.81,.74][j];finish=[59.23,58.53,58.81,58.65,58.59,58.41,58.59,58.78][j]
 for t,r in [(begin,-2),(begin+.57,12),(2.93,130),(56.47,130),(finish-.67,12),(finish,-3)]:amount.default_value=r;amount.keyframe_insert('default_value',frame=round(t*30)+1)
 delete=new('GeometryNodeDeleteGeometry');delete.domain='POINT';link(source.outputs[0],delete.inputs['Geometry']);link(mathnode('GREATER_THAN',threshold,amount),delete.inputs['Selection']);link(delete.outputs[0],sink.inputs[0]);mod=o.modifiers.new('Grid expansion','NODES');mod.node_group=g
 for fr,show in [(1,True),(91,False),(1692,True)]:mod.show_render=show;mod.show_viewport=show;mod.keyframe_insert('show_render',frame=fr);mod.keyframe_insert('show_viewport',frame=fr)
 for k,n in enumerate(g.nodes):n.location=(k*215,-(k%3)*185)
# Stream clusters in world space
for i in range(89):
 px=U(-17,17);py=U(21.8,43);pz=U(-.2,5);cloud=blocks('Data rain',[(U(-8,8),U(-3,3),U(0,24),0) for _ in range(17)],[blue]);o=obj3('Stream',cloud);q=V((px,py,pz));t=58.77-min(2.13,.07*(q-V((0,20,0))).length)-U(.21,.54);key(o,t,location=q);key(o,t+.93,location=q+V((px*.27,0,5)));scl(o,t,0);scl(o,t+.24,.098);scl(o,min(t+1.15,59.42),0)
for t,name in [(0,'White lattice'),(3,'Entry'),(10.7,'Contact'),(16.38,'Hit'),(18.6,'Shelter'),(22,'Peek'),(24,'Return'),(27.33,'KO A'),(32,'Trail'),(38,'Clearing'),(42,'Log'),(47.86,'KO B'),(53.08,'KO C'),(54,'YOU WIN'),(56.5,'Dissolve'),(59.5,'Grid')]:s.timeline_markers.new(name,frame=1+round(30*t))
