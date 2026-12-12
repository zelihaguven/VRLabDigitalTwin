# Yanlış konumlanmış kameraları ve uzaktaki noktaları COLMAP modelinden çıkarır.
import struct, sys, os, numpy as np
src, dst = sys.argv[1], sys.argv[2]
os.makedirs(dst, exist_ok=True)

def qrot(q):
    w,x,y,z=q
    return np.array([[1-2*(y*y+z*z),2*(x*y-w*z),2*(x*z+w*y)],[2*(x*y+w*z),1-2*(x*x+z*z),2*(y*z-w*x)],[2*(x*z-w*y),2*(y*z+w*x),1-2*(x*x+y*y)]])

raw=open(f'{src}/images.bin','rb').read(); off=8; ims=[]
for _ in range(struct.unpack_from('<Q',raw,0)[0]):
    iid,=struct.unpack_from('<i',raw,off); q=struct.unpack_from('<4d',raw,off+4); t=struct.unpack_from('<3d',raw,off+36)
    e=raw.index(b'\0',off+64); name=raw[off+64:e].decode(); n,=struct.unpack_from('<Q',raw,e+1)
    p2d=np.frombuffer(raw,dtype=[('x','<f8'),('y','<f8'),('id','<i8')],count=n,offset=e+9).copy()
    ims.append(dict(id=iid,head=raw[off:e+1],name=name,p2d=p2d,C=-qrot(q).T@np.array(t)))
    off=e+9+24*n

raw=open(f'{src}/points3D.bin','rb').read(); off=8; pts=[]
for _ in range(struct.unpack_from('<Q',raw,0)[0]):
    pid,=struct.unpack_from('<Q',raw,off); xyz=np.array(struct.unpack_from('<3d',raw,off+8))
    rgb=raw[off+32:off+35]; err,=struct.unpack_from('<d',raw,off+35); tl,=struct.unpack_from('<Q',raw,off+43)
    tr=np.frombuffer(raw,dtype=[('img','<i4'),('idx','<i4')],count=tl,offset=off+51).copy()
    pts.append((pid,xyz,rgb,err,tr)); off+=51+8*tl

C=np.array([i['C'] for i in ims]); med=np.median(C,0); d=np.linalg.norm(C-med,axis=1)
room=np.percentile([np.linalg.norm(p[1]-med) for p in pts],90)  # odanın yaklaşık yarıçapı
obs=np.array([(i['p2d']['id']>=0).sum() for i in ims])
bad={i['id'] for i,di,ob in zip(ims,d,obs) if di>room or ob<30}
for i,di,ob in zip(ims,d,obs):
    if i['id'] in bad: print(f"çıkarıldı: {i['name']}  uzaklık={di:.1f}  nokta={ob}")
good_max=max(di for i,di in zip(ims,d) if i['id'] not in bad)
keep={}
for pid,xyz,rgb,err,tr in pts:
    tr=tr[~np.isin(tr['img'],list(bad))]
    if len(tr)>=2 and np.linalg.norm(xyz-med)<2*good_max: keep[pid]=(xyz,rgb,err,tr)

with open(f'{dst}/images.bin','wb') as f:
    good=[i for i in ims if i['id'] not in bad]; f.write(struct.pack('<Q',len(good)))
    for i in good:
        p=i['p2d']; p['id'][~np.isin(p['id'],list(keep))]=-1
        f.write(i['head']); f.write(struct.pack('<Q',len(p))); f.write(p.tobytes())
with open(f'{dst}/points3D.bin','wb') as f:
    f.write(struct.pack('<Q',len(keep)))
    for pid,(xyz,rgb,err,tr) in keep.items():
        f.write(struct.pack('<Q3d',pid,*xyz)); f.write(rgb); f.write(struct.pack('<dQ',err,len(tr))); f.write(tr.tobytes())
open(f'{dst}/cameras.bin','wb').write(open(f'{src}/cameras.bin','rb').read())
print(f"kalan: {len(ims)-len(bad)} görüntü, {len(keep)} nokta (önce {len(ims)}, {len(pts)})")
