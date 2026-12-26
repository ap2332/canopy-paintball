# CANOPY Rebirth 3.0.0

Open CANOPY_Rebirth.blend in Blender 5.3. Use the camera view at frame 749 to check two damage values. Press Numpad 0 to inspect the meshes. Check the tree at frame 602, K.O. at 837 and YOU WIN at 1658. Select Render > Render Animation to write PNG files. The audio is packed. Use the video editor to extract the sound separately if necessary.

## Rebuild on Windows

Install Python 3.13, Blender 5.3 and FFmpeg. Add them to PATH. In the repository root, run these commands:

```sh
python -m pip install numpy opencv-python-headless scipy
python assets.py
cd Rebirth
python hd.py
python blade.py
python terrain.py
python mix.py
blender -b --factory-startup --python-exit-code 1 -P base.py
blender -b --factory-startup forest.blend --python-exit-code 1 -P build.py -P save.py
blender -b --factory-startup CANOPY_Rebirth.blend --python-exit-code 1 -P audit.py
blender -b --factory-startup CANOPY_Rebirth.blend -a
ffmpeg -framerate 30 -start_number 1 -i frames/%04d.png -i field.wav -c:v libx264 -crf 16 -pix_fmt yuv420p -c:a aac -b:a 256k CANOPY_Rebirth_1080p.mp4
```

The main scene uses one view layer. Each label is a mesh. Use an empty frames folder after you change the project. The renderer skips existing frames. The previous renderer in the repository root is for version 2 only.

[Poly Haven](https://polyhaven.com/) CC0 assets: brown_mud_leaves_01, forest_ground_04, bark_brown_02, mossy_rock, moss_wood, fern_02. The tools have separate licenses.
