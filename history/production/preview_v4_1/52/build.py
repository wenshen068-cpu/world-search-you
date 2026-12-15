"""Render only I-P1. Run with python -B build.py."""
import csv,sys,math,subprocess as sp
from functools import lru_cache
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw
OUT=Path(__file__).resolve().parent
ROOT=OUT.parents[2]
sys.path.insert(0,str(ROOT/'production/prep_v4_1/I-P1_50'))
import ip1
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
        self.pending=[]
        self.img=Image.new('RGBA',SIZE)
        self.actor=Image.new('L',SIZE)
        self.arc=Image.new('L',SIZE)
        ip1.dispatch(f,self)
        assert self.img.getchannel('A').getextrema()==(255,255)
        assert not np.any(np.asarray(self.arc)&(np.asarray(self.actor)>0)*255)
        return self.img.convert('RGB')
    def layer(self,op,keep=None):
        k=op['path']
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
        signature=tuple((o['path'],o['shift']) for o,_ in items)
        if signature not in self.groups:
            # Reassemble touching opaque cutouts BEFORE resampling, to avoid
            # a transparent seam wherever two complementary mattes meet.
            native=Image.new('RGBA',(1672,941))
            for o,_ in items:
                l=self.layers[o['path']]
                src=l.topil().convert('RGBA')
                dx,dy=np.divide(o['shift'],o['scale'])
                if dx or dy:
                    src=src.transform(src.size,Image.Transform.AFFINE,(1,0,-dx,0,1,-dy),Image.Resampling.BICUBIC)
                native.alpha_composite(src,l.bbox[:2])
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
        self.img.alpha_composite(pic,pos)
    def original(self,op,classify):
        self.classify=classify
        self.layer(op)
    def text(self,op):
        self.flush()
        self.img.alpha_composite(*letter(op['run'],op['ink']))

def build():
    backend=Backend()
    rows=[]
    trial=list(csv.DictReader((ROOT/'production/acceptance/art_fill_v4_1/I-P1_to_I-2c_trial.csv').open(encoding='utf-8-sig')))
    cmd=FF+['-y','-f','rawvideo','-pix_fmt','rgb24','-s','1280x720','-r','30','-i','-','-i',str(SONG),'-map','0:v','-map','1:a:0','-map_metadata','-1','-af','atrim=start_sample=815850:end_sample=933450,asetpts=PTS-STARTPTS','-c:a','aac','-b:a','256k','-c:v','libx264','-threads','2','-crf','12','-pix_fmt','yuv420p','-movie_timescale','44100','-movflags','+faststart',str(OUT/'52.mp4')]
    with sp.Popen(cmd,stdin=sp.PIPE) as proc:
        for f in range(555,635):
            row=ip1.summary(f)
            ref=trial[f-555]
            assert [str(f),row['comp'],row['W5_paper'],row['glass']]==[ref[k] for k in ('F','comp_or_hand_ref','IP1_label','IP1_glass')]
            im=backend.render(f)
            row.update(sample_in=f*1470,sample_out=(f+1)*1470,arc_px=np.count_nonzero(backend.arc),actor_px=np.count_nonzero(backend.actor),indigo_pct=round(100*np.mean(np.all(np.asarray(im)==[20,25,40],axis=2)),3))
            rows.append(row)
            if f in (555,561,563,565,572,579,586,592,593,612,613,624,625,627,629,630,631,634): im.save(OUT/f'F{f:04}.png')
            proc.stdin.write(im.tobytes())
        proc.stdin.close()
        assert proc.wait()==0
    with (OUT/'frames.csv').open('w',encoding='utf-8-sig',newline='') as out:
        w=csv.DictWriter(out,fieldnames=rows[0])
        w.writeheader()
        w.writerows(rows)
if __name__=='__main__': build()
