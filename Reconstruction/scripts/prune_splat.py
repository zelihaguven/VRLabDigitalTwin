# Removes floaters and everything outside the lab from a trained splat.
# Usage: python prune_splat.py lab_splat_29999.ply lab_splat_clean.ply
import sys, numpy as np
src, dst = sys.argv[1], sys.argv[2]
raw = open(src, 'rb').read(); h = raw.index(b'end_header\n') + 11; hdr = raw[:h].decode()
n = int(hdr.split('element vertex ')[1].split()[0]); k = hdr.count('property')
a = np.frombuffer(raw[h:], '<f4').reshape(n, k)
xyz = a[:, :3]; op = 1 / (1 + np.exp(-a[:, k-8])); sc = np.exp(a[:, k-7:k-4])
lo, hi = np.array([-2.9, -5.5, -1.3]), np.array([3.5, 2.5, 1.9])   # lab box in training coordinates
keep = np.all((xyz > lo) & (xyz < hi), 1) & (op > 0.1) & (sc.max(1) < 0.3)
b = a[keep]
open(dst, 'wb').write(hdr.replace(f'element vertex {n}', f'element vertex {len(b)}').encode() + b.tobytes())
print(f'{n} -> {len(b)} Gaussians, saved {dst}')
