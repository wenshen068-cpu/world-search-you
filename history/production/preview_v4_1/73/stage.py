from PIL import Image,ImageDraw
import finish_v4_1 as fx
lines=[
 ('Take a memory, insert to the past',[842,859,865,905,925,931,937],958,965,302,137,676,31),
 ('Which one is the sweetest?',[1052,1069,1075,1082,1086],1106,1110,242,82,704,38),
 ('Save it before the last',[1112,1121,1126,1139,1145],1164,1173,310,477,660,38)]
def cue(f):
 for i,(s,t,end,out,*_) in enumerate(lines):
  if t[0]<=f<out:
   n=sum(f>=a for a in t)
   return dict(lyric=s,word=s.split()[n-1],word_start=t[n-1],word_index=n,release=int(f>end))
 return dict(lyric='',word='',word_start='',word_index=0,release=0)
def stage(b,f,i):
 s,t,end,out,x,y,w,z=lines[i]
 if f<t[0]-(2 if i==2 else 0) or f>=out:return
 fade=fx.ink.ease((f-end)/(out-end))
 open_t=fx.ink.ease((f-t[0]+(2 if i==2 else 0))/7)
 h=52
 p=Image.new('RGB',(w,h),'#141928');d=ImageDraw.Draw(p)
 for v in (0,h-3):p.paste(fx.steel(w,3),(0,v))
 for u in range(10,w-8,8):d.line((u,4,u,5+2*(u%40==10)),'#687496')
 for u in (11,w-12):fx.rivet(p,u,25,5)
 ft=fx.font(z);a=(w-ft.getlength(s))/2
 spans=[]
 for word in s.split():
  spans.append((round(a),round(a+ft.getlength(word))))
  a+=ft.getlength(word+' ')
 n=sum(f>=j for j in t)-1
 if n>=0:
  age=f-t[n];u,v=spans[n];q=fx.ink.ease((age+1)/3)
  l,r=spans[max(n-1,0)]
  l=round(l+(u-l)*q);r=round(r+(v-r)*q)
  d.line((22,45,w-23,45),'#4b5372',2)
  d.line((22,45,l,45),'#8b5cf6',2)
  d.rectangle((l,43,r,47),'#c4acff')
  d.polygon([(r,47),(r+6,41),(r+6,47)],'#b7deff')
  for j,(word,(a,c)) in enumerate(zip(s.split(),spans)):
   color='#fff7e6' if j==n else '#e1e4f7' if j<n else '#939db6'
   d.text((a,37-(2 if j==n and age<2 else 0)),word,color,ft,anchor='ls')
  if n==len(t)-1 and age<10:
   p.paste(fx.sheen(p.crop((u,6,v,48)),(age+1)/11),(u,6))
 if fade:p=Image.blend(p,Image.new('RGB',p.size,'#adb1bd'),fade*.65)
 if i==2:
  radius=round(w/2*(.08+.40*(f-1110))) if f<t[0] else round(w/2*(.86+.14*open_t))
  # keep first word in view from its onset
  if f>=t[0]:radius=max(radius,round(w/2)-46)
  a,c=w//2-radius,w//2+radius
 else:a,c=0,round(w*(.29+.71*open_t))
 if i==0:c=w
 if fade:
  a+=round(w*.47*fade);c-=round(w*.47*fade)
 for u in (a,c-5):p.paste(fx.steel(5,h),(u,0))
 y+=round(3*(f==1172))
 fx.drop(b,x+a,y,c-a,h)
 b.paste(p.crop((a,0,c,h)),(x+a,y))
