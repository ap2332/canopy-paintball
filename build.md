# Build / 1.0.0

Use Blender 5.3, Python 3.13, OpenGL 3.3, and FFmpeg with NVIDIA NVENC. Use a GPU that accepts a 16384-pixel texture. Run these commands in the project folder. Put Blender and FFmpeg on PATH first.

```sh
python -m pip install numpy scipy moderngl opencv-python-headless
curl -Lf 'https://dl.polyhaven.org/file/ph-assets/HDRIs/extra/Tonemapped%20JPG/rainforest_trail.jpg' -o forest.jpg
ffmpeg -y -i forest.jpg -vf scale=4096:2048 light.jpg
blender -b --factory-startup -P marker.py
python movie.py
python sound.py
ffmpeg -y -i film.mp4 -i field.wav -c:v h264_nvenc -preset p6 -b:v 20M -maxrate 31M -bufsize 40M -c:a aac -b:a 224k -movflags +faststart Canopy.mp4
blender -b --factory-startup -P timeline.py
```

To change the marker, edit Marker.blend. Render one frame to marker.png. Then start again at `python movie.py`. To check one frame at 10.6 seconds, use `python movie.py 10.6`. Edit `battles` in movie.py to change the shot times. Run sound.py again after each change.

Environment: [Rainforest Trail, Poly Haven](https://polyhaven.com/a/rainforest_trail) (CC0). The tools have separate licenses.
