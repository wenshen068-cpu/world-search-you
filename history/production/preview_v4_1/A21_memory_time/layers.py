from timecode import *
import csv
from hashlib import sha256
def layers():
 path=D/'layers'
 path.mkdir(exist_ok=True)
 lines=[]
 for n,(a,b) in DUR.items():
    seen={}
    for f in range(a,b+1):
        z=draw(n,f)
        key=sha256(z.tobytes()).hexdigest()
        if key not in seen:
            file=f'{n:02}_F{f:04}.png'
            z.save(path/file)
            seen[key]=file
        file=seen[key]
        if lines and lines[-1][-1]==file:lines[-1][2]=f
        else:lines.append([n,f,f,*POS[n],offset(n,f),file])
 with (path/'placements.csv').open('w',newline='') as p:
    w=csv.writer(p)
    w.writerow(['memory','first_global_inclusive','last_global_inclusive','x','y','before_last_seen','png'])
    w.writerows(lines)
 for n,a,b,x,y,delta,file in lines:
    with I.open(path/file) as im:
        assert all(im.tobytes()==draw(n,f).tobytes() for f in range(a,b+1))
 print(len(lines),sum(row[2]-row[1]+1 for row in lines))
if __name__=='__main__':layers()