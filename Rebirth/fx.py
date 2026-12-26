col('08 • Paint & contacts');from mathutils import Matrix
b.ops.mesh.primitive_uv_sphere_add(segments=32,ring_count=16);temp=b.context.object;ball=temp.data;b.data.objects.remove(temp,do_unlink=True)
for f in ball.polygons:f.use_smooth=True
balls=[]
for m in paints:
 data=ball.copy();data.materials.append(m);balls.append(data)
def flight(t,p,q,idx,d=.16,r=.053):
 o=obj3('Paint • flight',balls[idx]);scl(o,t-.04,0);scl(o,t,r);scl(o,t+d,r);scl(o,t+d+.04,0);key(o,t,location=p);key(o,t+d,location=q)
 for fc in o.animation_data.action.layers[0].strips[0].channelbags[0].fcurves:
  for k in fc.keyframe_points:k.interpolation='LINEAR'
def splash(t,q,idx,wall=False):
 for j in range(16):
  o=obj3('Ink • spray',balls[idx] if j%3 else box(paints[idx]));a=U(0,6.28);v=V((cos(a),U(-.77,.63),sin(a)))*U(.18,.68);key(o,t,location=q);key(o,t+.22,location=q+v);key(o,t+.49,location=q+v*1.4-V((0,0,.68)));scl(o,t-.04,0);scl(o,t,U(.025,.079));scl(o,t+.48,0)
 if wall:
  for j in range(12):
   hit,pos,no,_=ob.closest_point_on_mesh(q+V((U(-.12,.12),U(-.08,.08),U(-.11,.11))))
   o=obj3("Pigment • painted surface",balls[idx]);o.location=pos;o.rotation_euler=no.to_track_quat("Z","Y").to_euler();size=(U(.02,.083),U(.021,.087),.011);scl(o,t-.034,0);key(o,t+.04,scale=size);key(o,57,scale=size);scl(o,57.18,0)
for n,(_,end,ang,ts) in enumerate(battles):
 for i,t in enumerate(ts):
  s.frame_set(1+round(t*30));p=gun.matrix_world@V((.034,1.045,-.126));q=motion(n,t+.16)+V((.27*sin(42*i),-.08,.29*cos(15*i)));flight(t,p,q,i%3);splash(t+.16,q,i%3)
for j,(n,t,kind) in enumerate(incoming):
 idx=[1,0,3][n];p=motion(n,t);xyz,angles,*_=pose(t+.44);q=V(xyz)+V((-.188,.14,-.16));wall=kind in ('tree','log')
 if kind=='miss':q+=V((-.29,-.71,.22))
 if wall:
  ob=b.data.objects['HERO • shelter bole' if kind=='tree' else 'Shelter log'];target=V((.33+.25*sin(t*3),12,1.4+.31*cos(t))) if kind=='tree' else V((.31,23,.87));hit,q,normal,_=ob.ray_cast(p,(target-p).normalized());assert hit;print('CONTACT',kind,tuple(q),flush=True)
 flight(t,p,q,idx,.44,.116)
 if kind!='miss':splash(t+.44,q,idx,wall)
 if kind=='hit':
  for i in range(14):
   o=obj3('Lens • washable dye',balls[idx],cam);o.location=(U(-.045,-.034),U(-.023,-.012),-.042);scl(o,t+.40,0);key(o,t+.45,scale=(U(.0003,.0024),U(.0006,.0036),.0001));scl(o,t+2.72,0)
# Shallow rain pools
water=material('Water • trail','353f37',0,.098);water.node_tree.nodes['Principled BSDF'].inputs['Metallic'].default_value=.64;pool=ball.copy();pool.materials.append(water)
for x,y,z in [(-.43,6.1,.062),(.51,17.62,.058),(-.18,18.17,.081)]:
 floor=b.data.objects["Trail"];hit,pos,no,_=floor.ray_cast(V((x,y,2)),V((0,0,-1)));o=obj3("Rain pool",pool);o.location=pos-V((0,0,.056));scl(o,1.56,0);key(o,2.2,scale=(.43,.68,.067));key(o,57,scale=(.43,.68,.067));scl(o,58,0)
