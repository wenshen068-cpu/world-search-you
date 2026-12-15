from qa import s,I
import numpy as np
from PIL import ImageDraw
b=I.new('RGB',(1200,1080),'#ece7dc')
draw=s.memory
def at(b,z,f,n,star,bun,h):
 global x,y,u,v,height
 x,y=map(round,star);u,v=map(round,bun);height=h
 b.alpha_composite(z)
 return b
for j,f in enumerate([591,1914,3076,3630,3662,5239]):
 s.memory=at
 p=s.render(f,None)
 s.memory=draw
 q=s.render(f,None)
 crop=x-76,y-83,x+124,y+97
 b.paste(p.crop(crop).resize((400,360)),((j%2)*600,(j//2)*360))
 b.paste(q.crop(crop),((j%2)*600+400,(j//2)*360))
 I.Image.paste(b,s.render([625,1930,3103,3693,3693,5266][j],None).crop(crop),((j%2)*600+400,(j//2)*360+180))
 print(f,star if False else (x,y),(u,v),height)
b.save("hair.png")

