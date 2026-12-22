"""Last 3 and first 3 frames around every cut: python scripts/check_cuts.py PLAN VIDEO OUT.jpg. Look for frames from the wrong camera."""
import cv2,sys,json,numpy as np
from render_style1 import timeline
plan,vid,out=sys.argv[1:4];sh=json.load(open(plan,encoding='utf-8'))['shots'];timeline(sh);c=cv2.VideoCapture(vid);F=[]
while 1:
    ok,im=c.read()
    if not ok:break
    F.append(cv2.resize(im,(108,192),interpolation=cv2.INTER_AREA))
rows=[];p=0
for i,s in enumerate(sh[:-1]):
    p+=s['n'];r=[]
    for k in range(-3,3):
        im=F[p+k].copy();cv2.putText(im,f"{i}|{k}",(3,186),0,.45,(0,0,255),1);r.append(im)
    r.append(np.full((192,14,3),255,np.uint8));rows.append(np.hstack(r))
while len(rows)%3:rows.append(rows[0]*0)
cv2.imwrite(out,np.vstack([np.hstack(rows[i:i+3]) for i in range(0,len(rows),3)]))
