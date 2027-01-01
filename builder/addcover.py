"""Append a 0.3 s cover still to the end of a reel. Use thumbnailOffset = printed ms in Buffer.
python3 addcover.py in.mp4 out.mp4 chip title sub shot_sec_from_end [y0 y1]"""
import sys, subprocess, json, os
sys.path.insert(0, os.path.dirname(__file__)); import cover
a = sys.argv[1:]; src, out, chip, title, sub, back = a[:6]
y0, y1 = (int(a[6]), int(a[7])) if len(a) > 7 else (560, 1360)
d = float(subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', src]))
tmp = out + '.shot.png'; cv = out + '.cover.png'
subprocess.run(['ffmpeg', '-loglevel', 'error', '-y', '-ss', str(d - float(back)), '-i', src, '-frames:v', '1', tmp], check=True)
cover.render(cv, chip, title, sub, tmp, y0, y1)
subprocess.run(['ffmpeg', '-loglevel', 'error', '-y', '-i', src, '-loop', '1', '-framerate', '30', '-t', '0.3', '-i', cv,
  '-f', 'lavfi', '-t', '0.3', '-i', 'anullsrc=r=48000:cl=stereo', '-filter_complex',
  '[1:v]format=yuv420p,setsar=1[c];[0:a]aresample=48000,aformat=channel_layouts=stereo[a0];[0:v][a0][c][2:a]concat=n=2:v=1:a=1[v][a]',
  '-map', '[v]', '-map', '[a]', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '20', '-r', '30', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '192k', '-movflags', '+faststart', out + '.tmp.mp4'], check=True)
os.replace(out + '.tmp.mp4', out); os.remove(tmp)
print(int(d * 1000) + 150)
