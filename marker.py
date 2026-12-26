import bpy as b, os, math
from mathutils import Vector as V
b.ops.wm.read_factory_settings(use_empty=True)
s=b.context.scene
s.world=b.data.worlds.new('Rainforest');s.world.use_nodes=True
n=s.world.node_tree; e=n.nodes.new('ShaderNodeTexEnvironment');e.image=b.data.images.load(os.path.abspath('light.jpg'));e.image.pack();e.image.filepath='//light.jpg';n.links.new(e.outputs[0],n.nodes['Background'].inputs[0]);n.nodes['Background'].inputs[1].default_value=1.7
def mat(name,c,m=0,r=.46,bump=.15):
 a=b.data.materials.new(name);a.use_nodes=True;t=a.node_tree;p=t.nodes.get('Principled BSDF');p.inputs[0].default_value=(*c,1);p.inputs['Metallic'].default_value=m;p.inputs['Roughness'].default_value=r
 q=t.nodes.new('ShaderNodeTexNoise');q.inputs['Scale'].default_value=95;u=t.nodes.new('ShaderNodeBump');u.inputs['Distance'].default_value=.00035;u.inputs['Strength'].default_value=bump;t.links.new(q.outputs[0],u.inputs['Height']);t.links.new(u.outputs[0],p.inputs['Normal']);return a
black=mat('Nitrile',(.016,.019,.022)); alloy=mat('Gunmetal',(.074,.09,.11),.78,.25);red=mat('Tangerine',(.94,.12,.012),.36,.3);glove=mat('Ranger',(.129,.126,.077),0,.73,.86);cloth=mat('Moss',(.052,.064,.036),0,.9,.9);white=mat('Bone',(.69,.66,.52));glass=mat('Visor',(.009,.021,.024),.6,.16)
def obj(pos,d,a,kind='box',r=.006,rot=(0,0,.19)):
 if kind=='box':b.ops.mesh.primitive_cube_add(size=1)
 elif kind=='tube':b.ops.mesh.primitive_cylinder_add(vertices=48,radius=.5,depth=1)
 else:b.ops.mesh.primitive_uv_sphere_add(radius=.5)
 o=b.context.object;o.location=pos;o.scale=d;b.ops.object.transform_apply(location=False,rotation=False,scale=True);o.rotation_euler=rot;o.data.materials.append(a)
 if kind!='ball':
  mod=o.modifiers.new('Edge','BEVEL');mod.width=r;mod.segments=4;o.modifiers.new('Normals','WEIGHTED_NORMAL')
 else:b.ops.object.shade_smooth()
 return o
def rod(p,q,d,a,k='tube',r=.003):
 p,q=V(p),V(q);return obj((p+q)/2,(d,d,(q-p).length),a,k,r,(q-p).to_track_quat('Z','Y').to_euler())
def x(y):return .236-.193*y
def barrel(y,Y,d,a,z=-.126):rod((x(y),y,z),(x(Y),Y,z),d,a,r=.001)
barrel(.45,1.04,.033,alloy)
for i in range(10):barrel(.92+i*.011,.925+i*.011,.035,black)
for l in [(.99,1.045,.039,red),(.77,.81,.04,red),(.56,.775,.047,black),(.408,.69,.06,alloy),(.39,.425,.058,black),(.421,.43,.062,red)]:barrel(*l)
for i in range(8):barrel(.695+i*.009,.699+i*.009,.051,alloy)
obj((x(.55),.55,-.152),(.06,.29,.06),black,r=.014)
for y in [.468,.635]:obj((x(y),y,-.21),(.052,.056,.145),black,r=.014)
rod((.123,.557,-.12),(.195,.54,-.049),.048,alloy);rod((.172,.55,-.07),(.199,.54,-.046),.055,red)
for z,d,a in [(-.069,.078,black),(-.043,.041,red),(-.025,.062,black)]:obj((.208,.53,z),(.14,.221,d),a,r=.03)
for i in range(4):obj((.137+i*.012,.465,-.012),(.006,.043,.006),alloy,r=.002)
for i in range(3): obj((.16+i*.012,.407+i*.002,-.027),(.006,.004,.019),white,r=.001,rot=(0,.4,.19))
for z,a,d in [(.007,alloy,.092),(.012,glass,.083)]:obj((.213,.49,z),(d,d,.009),a,'tube',.002)
for side,y in [(-1,.645),(1,.45)]:
 p=V((x(y)+side*.045,y,-.192));q=V((side*.42,.19,-.393));delta=(q-p).normalized();rod(p,q,.109,cloth);rod(p+delta*.058,p+delta*.115,.119,black)
 for i in range(10):rod(p+delta*(.112+i*.021),p+delta*(.144+i*.021),.123+.009*math.sin(i*2),cloth,r=.014)
 obj(p,(.105,.119,.111),glove,'ball');obj(p+V((side*.007,0,.032)),(.08,.099,.061),black,'ball')
 for i in range(4):
  h=V((x(y)-side*.012,y+.026,-.157-i*.021));rod(h,h+V((-side*.035,-.045,.004)),.025,glove,'ball');obj(p+V((side*.027,-.032+i*.021,.048)),(.034,.018,.014),glove,'ball')
 rod(p+V((0,-.035,.017)),p+V((-side*.042,.043,.077)),.04,glove,'ball')
 if side<0:
  c=p+delta*.09;obj(c+V((0,0,.056)),(.063,.059,.018),alloy,r=.008,rot=(0,0,-.6));obj(c+V((0,0,.066)),(.05,.047,.005),glass,r=.003,rot=(0,0,-.6))
b.ops.object.light_add(type='SUN',rotation=(.5,-.75,-.1));b.context.object.data.energy=3;b.context.object.data.angle=.2
b.ops.object.camera_add(rotation=(math.pi/2,0,0));s.camera=b.context.object;s.camera.data.lens=22
s.render.engine='CYCLES';s.cycles.samples=5;s.cycles.use_denoising=True;s.render.film_transparent=True;s.render.resolution_x=1920;s.render.resolution_y=1080;s.render.filepath='//marker.png';s.render.image_settings.file_format='PNG';s.render.image_settings.color_mode='RGBA'
b.ops.wm.save_as_mainfile(filepath=os.path.abspath('Marker.blend'));b.ops.render.render(write_still=True)
