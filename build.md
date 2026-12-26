# Build / 2.0.0

Use Blender 5.3, Python 3.13, OpenGL 3.3, and FFmpeg with NVIDIA NVENC. Use a GPU that accepts a 6144-pixel texture. Run these commands in the project folder. Put Blender and FFmpeg on PATH first.

```sh
python -m pip install numpy scipy moderngl opencv-python-headless
python assets.py
python grove.py
blender -b --factory-startup -P marker.py
python movie.py
blender -b --factory-startup -P rainforest.py
python sound.py
ffmpeg -y -i film.mp4 -i field.wav -c:v h264_nvenc -preset p6 -b:v 25M -maxrate 40M -bufsize 50M -c:a aac -b:a 224k -movflags +faststart Canopy.mp4
blender -b --factory-startup -P timeline.py
```

To change the marker, edit Marker.blend. Render one frame to marker.png. Then start again at `python movie.py`. To check one frame at 10.6 seconds, use `python movie.py 10.6`. Edit `battles` in movie.py to change the shot times. Run sound.py again after each change.

Open Rainforest.blend to inspect the terrain, plants, rocks, and camera path. Press Numpad 0 to leave the camera view. The file contains the environment and camera, not the final effects. The OpenGL renderer reads the same triangles from grove.npz. It adds wind, shadows, fog, creatures, and the marker. No panorama is used.

[Poly Haven](https://polyhaven.com/) assets (CC0): brown_mud_leaves_01, forest_ground_04, bark_brown_02, mossy_rock, moss_wood, fern_02. The tools have separate licenses.
