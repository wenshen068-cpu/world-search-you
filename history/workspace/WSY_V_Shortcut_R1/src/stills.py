"""Contact sheets, original-size frame grabs and transition inspection."""
from assemble import *
from PIL import Image,ImageDraw,ImageFont
STILLS=ROOT/'stills'
PICKS=[4693,4708,4726,4735,4763,4766,4773,4780,4797,4805,4810,4814,4819,4824,4833,4844,4848,4849]
PROOF=[4691,4692,4693,4694,4764,4765,4766,4767,4847,4848,4849,4850]
STRIP=[(4708,'切换模型'),(4726,'U-'),(4735,'U-Um?'),(4763,'按下回正'),(4773,'What?'),(4780,'右侧下压'),
       (4805,"What's"),(4814,'it'),(4833,'called?'),(4844,'纸带接入')]
def zh(px):return ImageFont.truetype('./inputs/Windows/Fonts/msyhbd.ttc',px)
def mono(px):return ImageFont.truetype(str(ROOT/'src/mono.ttf'),px)
def draw(framemap):
    w,h=752,423
    gap=20;pad=28;sub=58
    W=2*w+2*pad+gap;H=(h+sub)*5+pad+84
    sheet=Image.new('RGB',(W,H),'#131929')
    dr=ImageDraw.Draw(sheet)
    def letter(x,y,text,size,color='#eae8e2',fn=mono,anchor='lm'):
        dr.text((x,y),text,color,font=fn(size),anchor=anchor)
    letter(pad,39,'V   /   切换模型',35,'#f6f1e8',zh)
    letter(W-pad,40,'SEARCH_OS     R1    /    30 FPS',24,'#a8cfc7',anchor='rm')
    dr.line((pad,79,W-pad,79),fill='#54647e',width=1)
    for i,(f,s) in enumerate(STRIP):
        x=pad+(i%2)*(w+gap); y=84+(i//2)*(h+sub)
        color='#a4ddcf' if f<4766 else '#d8c6ef'
        letter(x,y+27,'F%d'%f,25,color)
        letter(x+123,y+27,s,24,'#f7f0e7',zh)
        letter(x+w,y+27,'+%.2f s'%((f-IN)/30),21,'#b6c1d5',mono,'rm')
        sheet.paste(framemap[f].resize((w,h),Image.Resampling.LANCZOS),(x,y+sub))
    sheet.save(STILLS/'V_R1_beats.jpg',quality=95,subsampling=0)
    # Three groups of contiguous frames at the V-b/c, c/d and d/e cuts.
    board=Image.new('RGB',(1920,3*308),'#131929'); dr=ImageDraw.Draw(board)
    for i,f in enumerate(PROOF):
        x=i%4*480;y=i//4*308
        dr.text((x+16,y+16),f'{part(f)}   F{f}',font=mono(20),anchor='lm',fill='#d5c6e6' if i%4>1 else '#a5e5d4')
        board.paste(framemap[f].resize((480,270),Image.Resampling.LANCZOS),(x,y+38))
    board.save(QA/'seams.jpg',quality=95,subsampling=0)
    # Both the actual small presentation and the same key at its two opposing stops.
    strip=Image.new('RGB',(1480,1308),'#131929');dr=ImageDraw.Draw(strip)
    for i,f in enumerate([4708,4735,4780,4805,4814,4833]):
        x=24+i%2*728;y=8+i//2*430
        dr.text((x,y+22),'F%d'%f,fill='#d7cae3',anchor='lm',font=mono(22))
        crop=(29,466,381,654) if i<2 else (105,276,809,652)
        im=framemap[f].crop(crop)
        if i<2:im=im.resize((704,376),Image.Resampling.LANCZOS)
        strip.paste(im,(x,y+42))
    strip.save(STILLS/'V_R1_key.png',compress_level=4)
def make():
    STILLS.mkdir(parents=True,exist_ok=True)
    frames={}
    for f,x in enumerate(frame_source(CLIP,0,N,rgb=True),IN):
        if f in PICKS or f in PROOF:
            frames[f]=Image.fromarray(x)
            if f in PICKS:frames[f].save(STILLS/f'F{f}.png',compress_level=3)
    draw(frames)
    for f,z in enumerate(frame_source(DUAL,0,N,2560,800,rgb=True),IN):
        if f in (4735,4833):
            Image.fromarray(z).save(STILLS/f'AB_F{f}.jpg',quality=96,subsampling=0)
if __name__=='__main__':make()

