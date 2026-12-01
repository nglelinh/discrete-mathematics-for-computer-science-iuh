"""shift_beats.py <mod> <giây_gốc>:<dài> [...] — dịch mốc BEATS trong vo_scripts_<mod>.py sau khi freeze.py đã chèn khung hình dừng (reel mạch/logic)."""
import re, sys, os
mod = sys.argv[1]; fz = [(float(a.split(':')[0]), float(a.split(':')[1])) for a in sys.argv[2:]]
p = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'vo_scripts_%s.py' % mod)
src = open(p).read(); a = src.index('BEATS = [')
def sh(m):
    t = float(m.group(1)); add = sum(d for at, d in fz if t >= at + 0.35 - 1e-6)
    return '    (%.2f, "' % (t + add) if add else m.group(0)
open(p, 'w').write(src[:a] + re.sub(r'^    \(([0-9.]+), "', sh, src[a:], flags=re.M))
