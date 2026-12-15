"""Render only I-P1. Run with python -B render.py."""
import csv,sys,math,subprocess as sp
from functools import lru_cache
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw
OUT=Path(__file__).resolve().parent
ROOT=OUT.parents[2]
sys.path.insert(0,str(ROOT/'production/prep_v4_1/I-P1_50'))
import ip1,cv2 as cv,finish_v4_1 as fx,re
Y,X=np.ogrid[:720,:1280]
light=np.maximum(np.exp(-((X-792)**2/220000+(Y-293)**2/121000)),.78*np.exp(-((X-287)**2/43000+(Y-403)**2/36000)))
grain=np.random.default_rng(41).normal(0,1.1,(720,1280))+np.sin((X+Y*2)*1.8)*.55
bg=Image.fromarray(([20,25,40]+(grain+light*6+1)[:,:,None]).astype('uint8')).convert('RGBA')
def motion(f):return [0,.65,1,.63,.22,0,0][(f-566)%7] if 567<=f<=592 else 0
def interpolate(k,f,l,layers):
 return l.topil().convert('RGBA'),l.bbox[:2]
def finish_actor(native,f):
 if 565<f<586 and (f-565)%7:
  # Follow the independent feature travels of the four head keys on their joined plate.
  rect=(665,72,1095,547)
  pic=native.crop(rect).convert('RGBa')
  y,x=np.indices((475,430),dtype='f'); X=x+665;Y=y+72
  u=(f-565)%7/7
  fall=np.clip((X-665)/63,0,1)*np.clip((1094-X)/95,0,1)*np.clip((Y-72)/100,0,1)*np.clip((546-Y)/78,0,1)
  near=np.exp(-((X-898)/80)**2-((Y-369)/64)**2)
  far=np.exp(-((X-797)/54)**2-((Y-360)/58)**2)
  jaw=np.exp(-((X-835)/75)**2-((Y-438)/60)**2)
  star=np.exp(-((X-973)/90)**2-((Y-278)/92)**2)
  dx=fall*u*(2+7.6*near+3.3*far+4.3*jaw+3.4*star)
  dy=-fall*u*(.25+1.42*near+1.22*far+.8*jaw)
  cy=437-(f-565)*.15
  dy-=np.exp(-((X-818-(f-565)*.95)/12)**2-((Y-cy)/9)**2)*(Y-cy)*.65*(586-f)/21
  native.paste(Image.fromarray(cv.remap(np.asarray(pic),x-dx.astype('f'),y-dy.astype('f'),cv.INTER_CUBIC),'RGBa').convert('RGBA'),rect[:2])
 s=motion(f)
 if s:
  for l,t,r,b,dx,dy in [(1260,548,1550,858,3.4,-2.1),(915,796,1170,935,-2.4,1.8),(732,522,838,719,-1.9,1.8)]:
   a=np.asarray(native.crop((l,t,r,b)).convert('RGBa'));y,x=np.indices(a.shape[:2],dtype='f')
   wt=(np.sin(np.pi*x/(r-l))*np.sin(np.pi*y/(b-t)))**2*s
   native.paste(Image.fromarray(cv.remap(a,x-dx*wt,y-dy*wt,cv.INTER_CUBIC),'RGBa').convert('RGBA'),(l,t))
 alpha=np.array(native.getchannel('A'))
 # Derive local edge density at subpixel resolution. Suppress internal holes and dark strays.
 soft=cv.GaussianBlur(alpha.astype('f')/255,(15,15),2.55)
 # Restrict the contour to exterior paper; no internal keylines.
 outside=cv.morphologyEx((alpha>100).astype('uint8'),cv.MORPH_CLOSE,cv.getStructuringElement(cv.MORPH_ELLIPSE,(41,41)))
 outside=cv.GaussianBlur(outside.astype('f'),(17,17),3)
 y,x=np.ogrid[:941,:1672]
 weight=np.clip(1-np.abs(soft-.32)*5.6,0,1)*np.clip((.56-outside)*4,0,1)
 weight*=np.where((x<848)&(y>538)&(y<755),.63,.29)
 weight[(x>785)&(x<949)&(y>398)&(y<524)]=0
 weight[757:802,752:950]=0
 edge=Image.new('RGBA',native.size,'#efece6')
 edge.putalpha(Image.fromarray((weight*255).astype('uint8')))
 native.alpha_composite(edge)
 return native

sys.path.insert(0,str(ip1.ART/'_work/lib'))
from psd_tools import PSDImage
SONG=ROOT/'v27_pack/argon_climax_v27_render_pack/audio/Mili - world. search (you);.mp3'
FF=['ffmpeg','-v','error','-threads','1','-filter_threads','1']
SIZE=(1280,720)
def walk(group,prefix=''):
    for l in group:
        if l.is_group(): yield from walk(l,prefix+l.name+'/')
        else: yield prefix+l.name,l

@lru_cache(None)
def letter(run,ink):
    # Local 4x4 subpixel coverage, using the runtime's own stroke/cut rule.
    n=4
    mask=Image.new('L',(1280*n,720*n))
    for g in run.glyphs:
        pts=[p for line in g.strokes for p in line]
        if not pts: continue
        x,y=np.floor(np.min(pts,axis=0)-g.radius-2).astype(int)*n
        r,b=np.ceil(np.max(pts,axis=0)+g.radius+2).astype(int)*n
        for j in range(y,b):
            for i in range(x,r):
                if g.hit(((i+.5)/n,(j+.5)/n)): mask.putpixel((i,j),255)
    mask=mask.resize(SIZE,Image.Resampling.BOX)
    box=mask.getbbox()
    layer=Image.new('RGBA',mask.crop(box).size,ink)
    layer.putalpha(mask.crop(box))
    return layer,box[:2]

class Backend:
    def __init__(self):
        self.layers=dict(walk(PSDImage.open(ip1.PSD)))
        self.cache={}
        self.masks={}
        self.groups={}
    def render(self,f):
        self.f=f
        self.pending=[]
        self.cover=Image.new("L",SIZE)
        self.img=Image.new('RGBA',SIZE)
        self.actor=Image.new('L',SIZE)
        self.arc=Image.new('L',SIZE)
        ip1.dispatch(f,self)
        assert self.img.getchannel('A').getextrema()==(255,255)
        assert not np.any(np.asarray(self.arc)&(np.asarray(self.actor)>0)*255)
        if f<631:
            m=Image.new('L',SIZE);ImageDraw.Draw(m).polygon([(241,361),(362,388),(362,437),(241,451)],255)
            a=np.array(self.img)
            yy,xx=np.mgrid[360:453,239:364]
            gain=(3*(yy%4==0)+7*((xx+.48*yy>470)&(xx+.48*yy<489)))*(np.asarray(m)[360:453,239:364]>0)
            a[360:453,239:364,:3]=np.clip(a[360:453,239:364,:3]+gain[:,:,None],0,255)
            self.img=Image.fromarray(a)
        if 561<=f<586:
            a=np.array(self.img)
            # Single jaw contour. Follow chin travel and terminate beneath the side lock.
            y,x=np.mgrid[338:373,664:720]
            u=max(0,(f-565)/21);dx=x-666-u*10
            edge=359.4-.26*dx-.0019*dx**2
            dz=y-edge
            gain=np.clip((x-668)/7,0,1)*np.clip((716+u*5-x)/6,0,1)*np.clip((dz+7)/3,0,1)*np.clip((11-dz)/3,0,1)
            gain*=np.clip((x-677+u*2-.32*dz)/1.25,0,1)+(np.clip((678-x)/4,0,1)*np.clip((2-dz)/2,0,1))
            gain=np.minimum(gain,1)
            line=np.clip(1.19-abs(dz-.1),0,1)*np.clip((701+u*7-x)/8,0,1)
            value=np.where((dz<0)[:,:,None],[254,226,193],[251,221,192]).astype('f')
            value+=np.clip((dz-3)*.58,-2,3)[:,:,None]
            value+=line[:,:,None]*([21,25,40]-value)
            old=a[338:373,664:720,:3]
            old[:]=np.round(old+(value-old)*gain[:,:,None]).clip(0,255)
            self.img=Image.fromarray(a)
        return self.img.convert('RGB')
    def layer(self,op,keep=None):
        k=op['path']
        if k.startswith('Argon/rim/') or (k.endswith('jaw_fill') and self.f<586):return
        if k=='clean/clean_indigo':
            self.img=bg.copy();return
        if k.endswith('tips_b'):op=dict(op,path=k[:-2])
        if keep is not None:
            if self.pending and keep!=self.pending[0][1]: self.flush()
            self.pending.append((op,keep))
            return
        self.flush()
        self.paint(op,keep)
    def flush(self):
        if not self.pending: return
        items,self.pending=self.pending,[]
        first,keep=items[0]
        signature=(self.f if 565<=self.f<593 else 0,)+tuple((o['path'],o['shift']) for o,_ in items)
        if signature not in self.groups:
            # Reassemble touching opaque cutouts BEFORE resampling, to avoid
            # a transparent seam wherever two complementary mattes meet.
            native=Image.new('RGBA',(1672,941))
            for o,_ in items:
                l=self.layers[o['path']]
                src,position=interpolate(o['path'],self.f,l,self.layers)
                dx,dy=np.divide(o['shift'],o['scale'])
                if dx or dy:
                    src=src.transform(src.size,Image.Transform.AFFINE,(1,0,-dx,0,1,-dy),Image.Resampling.BICUBIC)
                native.alpha_composite(src,position)
            if first['path'].startswith('Argon/'):
                if 561<=self.f<586:
                    # Persistent V8 neck-side curl replaces the discontinuous T1-3 cut at y512.
                    if not hasattr(self,'curl'):
                        sub=Image.new('RGBA',native.size)
                        for op in ip1.frame(593)['ops']:
                            k=op.get('path','')
                            if k.startswith(('Argon/rear_hair/','Argon/neck/head/')):
                                t=self.layers[k];sub.alpha_composite(t.topil().convert('RGBA'),t.bbox[:2])
                        self.curl=sub
                    rect=(744,477,850,581)
                    y,x=np.mgrid[477:581,744:850]
                    mix=np.clip(np.minimum.reduce([(y-477)/24,(581-y)/13,(x-744)/12,(850-x)/10]),0,1)
                    native.paste(self.curl.crop(rect),rect[:2],Image.fromarray((mix*255).astype('uint8')))
                native=finish_actor(native,self.f)
            box=native.getbbox()
            self.groups[signature]=(native.crop(box),ip1.xy(*box[:2]))
        src,origin=self.groups[signature]
        self.paint(dict(first,path=signature,origin=origin,shift=(0,0)),keep,src)
    def paint(self,op,keep,src=None):
        k=op['path']
        assert op['source']==ip1.PSD
        key=k,op['shift'],op['opacity'],op.get('refs'),op.get('state',{}).get('rotation',0)
        if key not in self.cache:
            if src is None: src=self.layers[k].topil().convert('RGBA')
            # PSD content rectangle captured part of the slanted gold bezel.
            # Keep that strip on the frame through C/E, including blink frames.
            if k in ('terminal/frame','terminal/content/lines'):
                content=self.layers['terminal/content/lines']
                pixels=np.array(content.topil().convert('RGBA'))
                yy,xx=np.indices(pixels.shape[:2])
                strip=yy+content.top <= 461+(xx+content.left-310)*39/166+4
                if k=='terminal/frame':
                    pixels[~strip]=0
                    frame=self.layers[k]
                    src.alpha_composite(Image.fromarray(pixels),(content.left-frame.left,content.top-frame.top))
                else:
                    pixels[strip]=0
                    src=Image.fromarray(pixels)
            if k=='foreground/desk_lip':
                # Limit the sleeve holdout to the desk side of the hair.
                hair=self.layers['Argon/rear_hair/roots_bun_ears']
                l=self.layers[k]
                alpha=hair.topil().getchannel('A').crop((l.left-hair.left,l.top-hair.top,l.right-hair.left,l.bottom-hair.top))
                src.putalpha(alpha.point(lambda a:0 if a else 255))
            if k==ip1.ARC and len(op['refs'])==1:
                arr=np.array(src)
                a,b=self.layers[k].bbox[:2]
                for j,i in zip(*np.nonzero(arr[:,:,3])):
                    if self.classify(int(a+i),int(b+j)) not in op['refs']: arr[j,i]=0
                src=Image.fromarray(arr)
            s=op['scale']
            x,y=np.add(op['origin'],op['shift'])
            pad=16 if k==ip1.ARC else 2
            l,t=max(0,int(x)-pad),max(0,int(y)-pad)
            w,h=min(1280-l,math.ceil(x+s*src.width)+pad-l),min(720-t,math.ceil(y+s*src.height)+pad-t)
            cx,cy=op['bindings']['original']['center'] if k==ip1.ARC else (0,0)
            rad=math.radians(key[-1])
            u,v=math.cos(rad)/s,math.sin(rad)/s
            # Inverse of a single clockwise rotation and source placement.
            mat=(u,v,(cx-x)/s+u*(l-cx)+v*(t-cy),-v,u,(cy-y)/s-v*(l-cx)+u*(t-cy))
            pic=src.convert('RGBa').transform((w,h),Image.Transform.AFFINE,mat,Image.Resampling.BICUBIC).convert('RGBA')
            if op['opacity']!=1: pic.putalpha(pic.getchannel('A').point(lambda z:z*op['opacity']))
            self.cache[key]=pic,(l,t)
        pic,pos=self.cache[key]
        if keep is not None and keep!=(ip1.ROI,):
            if keep not in self.masks:
                m=Image.new('L',SIZE)
                draw=ImageDraw.Draw(m)
                for x,y,r,b in keep: draw.rectangle((x,y,r-1,b-1),255)
                self.masks[keep]=m
            l,t=pos
            pic=Image.composite(pic,Image.new('RGBA',pic.size),self.masks[keep].crop((l,t,l+pic.width,t+pic.height)))
        if k==ip1.ARC: self.arc.paste(pic.getchannel('A'),pos)
        elif keep is not None: self.actor.paste(255, pos+(pos[0]+pic.width,pos[1]+pic.height),pic.getchannel('A'))
        self.cover.paste(255,pos+tuple(np.add(pos,pic.size)),pic.getchannel("A"))
        self.img.alpha_composite(pic,pos)
    def original(self,op,classify):
        self.classify=classify
        self.layer(op)
    def text(self,op):
        self.flush()
        run=op['run']
        if run.layer=='paper':
            tag=Image.new('RGBA',(700,42));fx.text(tag,0,20,run.text,23,'#efece6',False)
            cut=tag.getchannel('A');dd=ImageDraw.Draw(cut)
            for g in run.glyphs:
                for box,_ in g.chips:
                    x,y=int((box[0]-53)*1.39),int(box[1]-54)+20
                    if 0<=x<700 and 0<=y<42 and cut.getpixel((x,y))>190:dd.rectangle((x,y,x+1,y),fill=120)
            tag.putalpha(cut)
            self.img.alpha_composite(tag.resize((520,42),fx.L),(53,34))
        else:self.img.alpha_composite(*letter(run,op['ink']))


