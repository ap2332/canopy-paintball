import bpy as b,os
b.ops.wm.read_factory_settings(use_empty=True);s=b.context.scene;s.render.fps=30;s.frame_end=900;s.render.resolution_x=1920;s.render.resolution_y=1080
q=s.sequence_editor_create().strips
for k,fn in enumerate([q.new_movie,q.new_sound]):
 a=fn('Canopy / '+['Picture','Sound'][k],os.path.abspath('Canopy.mp4'),k+1,1)
 if not k:a.filepath='//Canopy.mp4'
 if k:a.sound.filepath='//Canopy.mp4'
for t,label in [(0,'Grid'),(3,'Trail'),(7,'Contact'),(10,'Paint'),(15,'K.O.'),(18,'Advance'),(22,'Turn'),(26,'YOU WIN'),(29.5,'Grid')]:s.timeline_markers.new(label,frame=int(30*t)+1)
area=max(b.context.screen.areas,key=lambda x:x.width*x.height);area.type="SEQUENCE_EDITOR";area.spaces.active.view_type="SEQUENCER_PREVIEW"
s.frame_set(320);b.ops.wm.save_as_mainfile(filepath=os.path.abspath('Canopy.blend'))
