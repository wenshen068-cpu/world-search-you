import sys
sys.path.append("..")
import scene as s
frames=list(map(int,sys.argv[1:]))
out=s.I.new("RGB",(1440,270*((len(frames)+2)//3)))
for i,f in enumerate(frames):
 b=s.render(f,None) if hasattr(s,"render") else s.match(f) if f<5594 else s.align(f) if f<5810 else s.pursuit(f)
 b.thumbnail((480,270));s.tx(b,50,252,f,16,s.A)
 out.paste(b,(480*(i%3),270*(i//3)))
out.save("sample.jpg",quality=94)

