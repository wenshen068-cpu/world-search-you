from qa import s,I
a=I.new('RGB',(1050,1200))
fs=[3062,3063,3064,3065,3066,3067,3068,3069,3070,5247,5250,5253]
for i,f in enumerate(fs):
 frame=s.render(f,None)
 a.paste(frame.crop((350,105,700,405) if f<4000 else (410,338,760,638)),((i%3)*350,(i//3)*300))
a.save('grip_motion.png')
s.render(1914,None).crop((330,440,590,630)).resize((520,380)).save('egg_reflection.png')
