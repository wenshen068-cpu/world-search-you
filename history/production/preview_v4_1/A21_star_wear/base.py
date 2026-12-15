from pathlib import Path
import sys, numpy as np, json, os, cv2 as cv
from PIL import Image as I,ImageDraw
import subprocess as sp
D=Path(__file__).resolve().parent
A,R2,R3,Q=[D.parent/x for x in ['A21_memory','A21_memory_R2','A21_memory_R3','A21_09_quiet']]
sys.path[:0]=[str(A),str(R2)]
import make as m,disperse,pin
from disperse import TIME
from pin import tile
C=D/'checks'
N=[1,2,3,4,5,7,8,9]
RUN={i:((6500,6634) if i==7 else (7727,7831) if i==8 else m.RUN[i]) for i in N}
def src(i):
 if i==9:return Q/'09_F8273-8426_lossless.mkv'
 return (A if i==7 else R3)/'parts'/f'{i:02}.mkv'
def meta(i):
 p=Q/'tiles.jsonl' if i==9 else src(i).with_suffix('.jsonl')
 return {a['f']:a for a in map(json.loads,p.read_text().splitlines())}
def area(i):
 row=meta(i)[TIME[i][5]]
 x,y=map(round,row['star'])
 return (x-86,y-86,x+86,y+86)
def span(i):return range(TIME[i][6]+1,TIME[i][5]+1)
def outf(i):return D/'parts'/f'{i:02}.mkv'
