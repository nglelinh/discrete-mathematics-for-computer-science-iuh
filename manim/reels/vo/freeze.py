"""freeze.py <reel> <giây_gốc>:<dài> [...]  — chèn khung hình dừng vào bản không tiếng (không render lại), dịch mốc lời dẫn từ đó trở đi.
Mốc là thời điểm trong video GỐC (nên đặt = mốc phụ đề đoạn kế - 0.35 s). Sửa vo/narration_dm.py tại chỗ (các mốc >= giây_gốc cộng thêm dài)."""
import os, re, subprocess, sys, shutil
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from narration_dm import REELS
reel = sys.argv[1]; fz = sorted((float(a.split(':')[0]), float(a.split(':')[1])) for a in sys.argv[2:])
d = os.path.join(HERE, '..', 'media', 'vo_cache', reel)
cur = os.path.join(d, 'silent.mp4'); orig = os.path.join(d, 'silent_orig.mp4')
if not os.path.exists(orig): shutil.copy(cur, orig)
# dựng từ bản gốc
parts, labels, prev = [], [], 0.0
for i, (at, dur) in enumerate(fz):
    parts.append(f"[0:v]trim={prev}:{at},setpts=PTS-STARTPTS,tpad=stop_mode=clone:stop_duration={dur}[p{i}]"); labels.append(f"[p{i}]"); prev = at
parts.append(f"[0:v]trim=start={prev},setpts=PTS-STARTPTS[pl]"); labels.append("[pl]")
fc = ";".join(parts) + ";" + "".join(labels) + f"concat=n={len(labels)}:v=1:a=0[v]"
tmp = os.path.join(d, 'silent_new.mp4')
subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", orig, "-filter_complex", fc, "-map", "[v]", "-c:v", "libx264", "-crf", "26", "-preset", "slow", "-pix_fmt", "yuv420p", "-r", "60", "-movflags", "+faststart", "-an", tmp], check=True)
os.replace(tmp, cur)
# dịch mốc trong narration_dm.py (đọc lại từ mốc gốc ghi trong REELS hiện hành: chỉ chạy một lần cho mỗi lần chèn)
src = open(os.path.join(HERE, 'narration_dm.py')).read()
a = src.index(f"REELS['{reel}']"); b = src.index("\n])", a)
blk = src[a:b]
def shift(m):
    t = float(m.group(1)); add = sum(dur for at, dur in fz if t >= at + 0.35 - 1e-6)
    return f"({round(t + add, 2)}, '" if add else m.group(0)
blk2 = re.sub(r"\(([0-9.]+), '", shift, blk)
open(os.path.join(HERE, 'narration_dm.py'), 'w').write(src[:a] + blk2 + src[b:])
print("đã chèn", fz, "-> video", subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", cur], text=True).strip())
