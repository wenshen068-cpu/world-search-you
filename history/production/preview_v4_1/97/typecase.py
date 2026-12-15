from ui import *
# W4 uses 110 x 180 units and a 32-unit stem. These are the expanded
# outlines of the condensed search cut, with mitered corners and deep counters.
stems={
'S':[[10,0,100,0,110,10,110,54,77,54,77,29,33,29,33,72,100,72,110,82,110,170,100,180,10,180,0,170,0,126,33,126,33,151,77,151,77,104,10,104,0,94,0,10]],
'E':[[0,0,109,0,109,31,34,31,34,73,94,73,94,104,34,104,34,149,109,149,109,180,0,180]],
'A':[[0,180,0,12,12,0,98,0,110,12,110,180,76,180,76,113,34,113,34,180],[34,31,76,31,76,83,34,83]],
'R':[[0,0,96,0,110,14,110,90,97,103,80,103,115,180,77,180,45,103,34,103,34,180,0,180],[34,31,76,31,76,73,34,73]],
'C':[[0,12,12,0,98,0,110,12,110,59,76,59,76,31,34,31,34,149,76,149,76,121,110,121,110,168,98,180,12,180,0,168]],
'H':[[0,0,34,0,34,73,76,73,76,0,110,0,110,180,76,180,76,104,34,104,34,180,0,180]],
'I':[[0,0,66,0,66,30,50,30,50,150,66,150,66,180,0,180,0,150,16,150,16,30,0,30]],
'N':[[0,0,35,0,80,106,78,0,110,0,110,180,76,180,30,73,32,180,0,180]],
'G':[[0,12,12,0,98,0,110,12,110,55,76,55,76,31,34,31,34,149,76,149,76,111,55,111,55,80,110,80,110,180,12,180,0,168]],
'F':[[0,0,110,0,110,31,34,31,34,74,94,74,94,105,34,105,34,180,0,180]],
'O':[[0,13,13,0,97,0,110,13,110,167,97,180,13,180,0,167],[34,31,76,31,76,149,34,149]],
'M':[[0,0,34,0,55,65,76,0,110,0,110,180,79,180,79,79,55,143,31,79,31,180,0,180]],
"'":[[1,0,30,0,30,35,12,55,0,55,9,31,1,31]],
'-':[[0,77,62,77,62,107,0,107]]
}
@lru_cache(None)
def slug(s,w,h):
 widths=[max(stems[c][0][::2]) for c in s]
 r=w*3/(sum(widths)+12*(len(s)-1))
 m=I.new('L',(w*3,h*3))
 x=0
 for c,a in zip(s,widths):
  for k,path in enumerate(stems[c]):
   poly(m,[(round((x+u)*r),round(v*h/60)) for u,v in zip(path[::2],path[1::2])],0 if k else 255)
  x+=a+12
 return m.resize((w,h),L)
def stamp(b,z,x,y,c):
 b.paste(c,(x,y,x+z.width,y+z.height),z)
def title(b,f,mask):
 if f<5800 or f>5966:return
 if f==5891:f=5890
 if f<5890:
  # The subject is a turned piece of type, seated on the same cap-height.
  u=prog(f,5808,5811)
  p=slug("I'M",144,62).transpose(I.Transpose.ROTATE_90)
  stamp(b,p,49,68,U if u<.55 else N)
 if f<5810:return
 a=max(g for g in [5810,5824,5836,5850,5862,5876,5890,5904,5916,5930,5942,5956] if f>=g)
 choose=a in [5810,5836,5862,5890,5916,5942]
 t=prog(f,5916,5928);scale=1-.39*t
 # Locked letter positions for all of S6 and the first pull.
 for j,(s,x,w,first) in enumerate([('SEARCHING',139,714,5810),('FOR',887,316,5824)]):
  if f<first:continue
  active=choose==(j==0)
  left=round(640+(x-640)*scale-25*t)
  top=round(66-49*t);h=round(144*scale)
  z=slug(s,round(w*scale),h)

  x,y=left-7,top-7;w,h=z.width+14,z.height+14
  m=np.pad(np.asarray(z),7)
  area=(x,y,x+w,y+h);under=np.asarray(b.crop(area)).copy()
  # Hard negative impression. Strokes remain opaque when the paw meets type.
  palm=mask[y:y+h,x:x+w] if mask is not None else np.zeros_like(m)
  edge=cv.dilate(m,cv.getStructuringElement(cv.MORPH_ELLIPSE,(13,13)))
  if f>5891:
   gray=cv.cvtColor(under,cv.COLOR_RGB2GRAY)
   k=np.clip((218-gray.astype('f'))/108,0,1)
   b.paste(PAPER,area,I.fromarray(np.uint8(k*edge)))
  # Palm is a deep-violet printing block. Leave the pad and its heart visible outside the contact edge.
  b.paste('#4a236f',area,I.fromarray(cv.min(palm,edge)))
  gs=I.fromarray(m)
  # Slight relief registered to the plate, never an RGB ghost.
  b.paste('#9173ae' if active else '#787792',(x+2,y+3,x+w+2,y+h+3),gs)
  b.paste('#7237ab' if active else N,area,gs)
  b.paste('#fffaf0',area,I.fromarray(cv.min(m,palm)))
  # A freshly struck ink seam traverses the solid glyphs on each stress.
  if active and f-a<=6:
   xx=np.arange(w)[None,:]-np.arange(h)[:,None]*.24
   loc=-h*.24+(w+h*.24)*prog(f,a-1,a+6)
   sh=np.uint8((abs(xx-loc)<5)|((xx-loc>11)&(xx-loc<14)))
   b.paste('#9957d1',area,I.fromarray(sh*cv.subtract(m,palm)))
def cry(b,f):
 if not 5968<=f<=5986:return
 z=slug('A-AH',192,51)
 stamp(b,z,546,645,'#493963')
 stamp(b,z,544,643,W if f<5974 else H)
 for side in (-1,1):
  x=640+side*110
  for i in range(14):
   d=sin(i*.64-.7*(min(f,5980)-5968));amp=round(2+abs(d)*11*(1-i/16))
   ln(b,[x+side*i*6,668-amp,x+side*i*6,668+amp],G,2)
