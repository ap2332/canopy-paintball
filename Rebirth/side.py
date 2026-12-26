import bpy as b,os
from mathutils import Vector as V
s=b.context.scene;s.frame_set(749);cam=s.camera;cam.parent=None;cam.location=(-2.05,13.21,1.93);cam.rotation_euler=(V((-.75,15.03,1.58))-cam.location).to_track_quat('-Z','Y').to_euler();cam.data.lens=21;s.render.filepath=os.path.abspath('Side.png');b.ops.render.render(write_still=True)
