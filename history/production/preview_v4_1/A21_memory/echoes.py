"""Continuity inserts for the A20-based preview only. Independent R2 is not read or written."""
from pathlib import Path
from functools import lru_cache
from PIL import Image,ImageDraw
import importlib.util,sys,numpy as np
from pin import draw_pin
from vi.scene import brace
D=Path(__file__).resolve().parent
sys.path.append(str(D.parent/'A20_R1'))
spec=importlib.util.spec_from_file_location('a20_vi_ref',D.parent/'A20_R1/vi/scene.py')
ref=importlib.util.module_from_spec(spec);spec.loader.exec_module(ref)
old_panel=ref.panels
old_sheet=ref.sheet
@lru_cache(None)
def head():
 clean=Image.open(D/'vi/K1_clean.png').convert('RGBA').resize((1708,1168),Image.Resampling.LANCZOS)
 draw_pin(clean,609*1708/1516,311*1168/1037,193)
 return clean.crop((517,218,798,557))
@lru_cache(None)
def socket():
 b=Image.new('RGB',(200,250));brace(b,100,238,128,219)
 draw_pin(b,100,174,84)
 return b.crop((31,126,169,238))
@lru_cache(None)
def master():
 back=Image.open(ref.M97/'master4x.png').convert('RGB')
 a=head();back.paste(a,(1256+517,36+218),a)
 back.paste(socket().resize((144,116),Image.Resampling.LANCZOS),(739*4-72,419*4))
 return np.asarray(back)
@lru_cache(None)
def sheet():
 z=old_sheet().copy()
 m=Image.fromarray(master()).resize(z.size,Image.Resampling.LANCZOS)
 for rect in [(442,64,515,160),(720,417,759,451)]:z.paste(m.crop(rect),rect[:2])
 return z
@lru_cache(None)
def panels(j):
 b=old_panel(j).copy()
 if j==0:
  # Replace the short post in the same 478 x 220 viewport. The other panels/keys are untouched.
  b.paste(socket().resize((70,56),Image.Resampling.LANCZOS),(210,126))
 return b
ref.panels=panels;ref.pressmaster=master;ref.sheet=sheet
def render(f,base):
 # Composite against the A20 intermediate, holding its typography and motion.
 if 5604<=f<=5694 or 5916<=f<=6017:return ref.render(f,None)
 return base
