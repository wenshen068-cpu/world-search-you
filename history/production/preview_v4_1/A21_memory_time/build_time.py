from timecode import *
import shutil
if __name__=='__main__':
 for n,(l,h) in RUN.items():
    if n==9:
        shutil.copyfile(src(n),dest(n))
        print('09 unchanged')
        continue
    p=m.encoder(dest(n)); count=0
    try:
        for f,im in enumerate(m.frames(src(n),0,h-l),l):
            p.stdin.write(overlay(n,f,im).tobytes())
            count+=1
    finally:
        p.stdin.close()
        assert p.wait()==0
    assert count==h-l+1
    print(n,count,flush=True)