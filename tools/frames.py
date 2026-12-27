"""Sample an authorized local video. Python 3.9+, Pillow, FFmpeg."""
import argparse, csv, subprocess, tempfile
from pathlib import Path
from PIL import Image, ImageDraw

p = argparse.ArgumentParser(description=__doc__)
p.add_argument("video", type=Path)
p.add_argument("out", type=Path)
p.add_argument("--start", type=float, default=0)
p.add_argument("--end", type=float, required=True)
p.add_argument("--step", type=float, default=5)
p.add_argument("--full", action="store_true", help="keep native-resolution stills")
a = p.parse_args()
if not a.video.is_file() or not (0 <= a.start < a.end and a.step > 0):
    p.error("check input file and time range in seconds")
if (a.end-a.start)/a.step > 600:
    p.error("over 600 samples, split the range or increase --step")
a.out.mkdir(parents=True, exist_ok=False)
with tempfile.TemporaryDirectory() as tmp, (a.out/"frames.csv").open("w",newline="",encoding="utf-8-sig") as f:
    w = csv.writer(f)
    w.writerow(["video","sample_s","sheet","cell","still"])
    n = 0
    for i in range(600):
        t = a.start + i*a.step
        if t >= a.end: break
        frame = (a.out if a.full else Path(tmp))/("f%04d.jpg"%i)
        cmd = ["ffmpeg","-nostdin","-loglevel","error","-ss",str(t),"-i",str(a.video.resolve()),"-frames:v","1"]
        if not a.full: cmd += ["-vf","scale=384:216:force_original_aspect_ratio=decrease"]
        subprocess.run(cmd+["-q:v","2",str(frame)],check=True)
        if not frame.exists(): break
        j = i%16
        if j == 0:
            sheet = Image.new("RGB",(1536,960),"#121923")
            name = "sheet-%03d.jpg"%(i//16+1)
        x,y = j%4*384,j//4*240
        with Image.open(frame) as im:
            im.thumbnail((384,216))
            sheet.paste(im,(x+(384-im.width)//2,y+(216-im.height)//2))
        ImageDraw.Draw(sheet).text((x+8,y+220),"%02d   %09.3f s"%(j+1,t),fill="white")
        w.writerow([a.video.name,round(t,3),name,j+1,frame.name if a.full else ""])
        n += 1
        if j == 15: sheet.save(a.out/name,quality=88)
    if not n: raise SystemExit("No frames. Check duration.")
    if n%16: sheet.save(a.out/name,quality=88)
    print(n,"samples", (n+15)//16, "sheets")
