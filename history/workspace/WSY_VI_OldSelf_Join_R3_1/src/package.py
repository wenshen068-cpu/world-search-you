from pathlib import Path
import csv,hashlib,json,sys,os,subprocess as sp
import cv2 as cv,numpy as np
from PIL import Image,ImageDraw,ImageFont
ROOT=Path(__file__).resolve().parents[1]
P=ROOT/'work/rgb';A=ROOT/'assets';M=ROOT/'media'
REVIEW=ROOT/'review'
PRE=ROOT.parent/'WSY_VI_Pursuit_R3'
MID=ROOT.parent/'WSY_VI_Climax_R2_2'
PROD=Path.home()/'Documents/MV/world. search (you);/production/preview_v4_1'
END=PROD/'A20_R1'
SOURCE=PROD/'93/song.mp3'
def sha(p):
 with p.open('rb') as fp:return hashlib.file_digest(fp,'sha256').hexdigest()
def raw(*args):
 return sp.check_output(['ffmpeg','-v','error','-nostdin','-y',*map(str,args)])
def probe(p):
 return json.loads(sp.check_output(['ffprobe','-v','error','-show_streams','-of','json',p]))['streams']

