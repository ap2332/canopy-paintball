import bpy as b,os
s=b.context.scene
for im in b.data.images:
 if im.source=='FILE':im.pack();im.filepath='//'+os.path.basename(im.filepath)
s.render.use_sequencer=False;s.render.resolution_percentage=100;s.render.filepath='//frames/';s.render.image_settings.file_format='PNG';s.render.image_settings.compression=12;s.eevee.taa_render_samples=6
if os.path.exists('field.wav'):
 a=s.sequence_editor_create().strips.new_sound('60s • canopy mix',os.path.abspath('field.wav'),1,1);a.sound.filepath='//field.wav';b.ops.file.pack_all()
s.frame_set(749);b.ops.wm.save_as_mainfile(filepath=os.path.abspath('CANOPY_Rebirth.blend'),compress=True)
