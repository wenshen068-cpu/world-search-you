"""Frame-quantized impulse response. Distances in 720p pixels. All three shots share a flight clock."""
from math import *
from types import SimpleNamespace as State
START=(6018,6044,6070)
HIT=(6024,6050,6076)
BREAK=(6037,6063,6088)
END=(6043,6069,6093)
V0=(.28,.25,.22)
V1=(1.075,1.108,1.14)
AMPS=(10,14,18)
DEGS=(1.2,1.6,2.0)
PUSH=(1,1,1,1.018,1.086,1.26,1.70,2.84,5.52)
def clock(f):
 # The same flight carries over the three editorial cuts. Hold the entire raster for one interval.
 if f<6012:return 0.
 v=0.
 for k in range(6012,f+1):
  i=int(k>=6044)+int(k>=6070)
  speed=(1,1.22,1.48)[i]
  if k<6018:speed=(.15,.26,.42,.68,.88,1)[k-6012]
  if k==HIT[i]+1:speed=0
  elif HIT[i]+1<k<BREAK[i]:speed*=.29
  elif k>=BREAK[i]:speed*=1.15+.08*(k-BREAK[i])
  v+=speed
 return v
def motion(f):
 i=int(f>=6044)+int(f>=6070)
 j=f-START[i];hit=f-HIT[i];k=f-BREAK[i];n=END[i]-BREAK[i]
 s=State(f=f,intensity=i,j=j,t=clock(f),stop=hit in (0,1),h=hit,b=k,
  z=max(0,(k+1)/(n+1)),dist=0,stage=0,load=0,shard=1.,lens=1.,x=0.,y=0.,angle=0.,
  tx=0.,ty=0.,sx=1.,sy=1.,lean=0.,pointer=-47,pressure=1.36,power=1.,flow=clock(f)-clock(f-1),
  phase='俯冲',event='',speed=1.,snap=f-1 if hit==1 else f)
 if f==6094:
  s.phase='落纸';s.event='清场';s.pointer=-47+3*sin(85*.19);s.sy=.96;s.ty=55;s.power=s.speed=s.flow=0;return s
 if j<0:
  d=f-6009;s.phase='按住' if not d else '后蓄' if d<3 else '冲出印床'
  s.event={0:'按下 R',2:'后蓄最低点',3:'起跑',8:'冲出印床'}.get(d,'')
  s.speed=PUSH[d];s.ty=[3,9,17,7,-1,-8,-12,-16,-19][d]
  s.sx=[1.012,.992,.973,.99,1,1.009,1.017,1.024,1.031][d]
  s.sy=[.95,.98,.953,1.043,1.038,1.025,1.012,1.005,1.002][d]
  s.pointer=[-39,-41,-37,-56,-53,-51,-50,-49,-49][d]
  s.pressure=[1.18,1.29,1.38,1.53,1.45,1.42,1.4,1.4,1.4][d]
  s.lean=[0,0,.014,-.02,-.035,-.052,-.07,-.081,-.088][d]
  s.power=[0,0,0,.18,.37,.6,.85,1.12,1.25][d]
  return s
 r=min(1,j/6)
 s.speed=V0[i]*(V1[i]/V0[i])**r
 if hit<0:
  s.event='起冲' if j==0 else ''
  s.ty=-19+14*r**2 if not i else -12+9*r**2
  s.sx=(1.03-.018*r if not i else 1+.035*r)
  s.sy=1+.038*r;s.lean=-(.088+.044*r)
  s.power=1.25+.3*r;s.pressure=1.4+.065*r;s.pointer=-49-5*r
  return s
 mag=AMPS[i];deg=DEGS[i];sign=(-1,1,-1)[i]
 step=max(0,hit-1)
 s.stage=1+int(hit>=6)+int(hit>=9)
 s.load=min(1,(hit+1)/(BREAK[i]-HIT[i]))
 if s.stop:s.load=.08
 if k<0:
  amp=(1,-.63,.39,-.24,.14,-.09,.07,-.07,.08,-.10,.117,-.134)[step]
  s.x=amp*sign*mag*(.42,1,.72)[i]
  s.y=amp*mag*(1,.53,1)[i]
  s.angle=sign*amp*deg
  s.power=(.835,.53,.42,.39)[min(3,step)]+.22*s.load
  if hit<=2:
   s.phase='接触';s.event=('撞停','保持','反冲')[hit]
  else:
   s.phase='过载'
   if k==-1:s.event='过载峰值'
  if step<4:
   s.sx=(1.05,.977,1.014,1)[step];s.sy=(.90,1.063,.978,1)[step]
   s.ty=(7,-7,3,0)[step];s.tx=sign*(4,-3,2,0)[step]
   s.lean=(.044,-.048,.02,0)[step]
   s.pointer=(-34,-60,-43,-49)[step];s.pressure=(1.12,1.57,1.26,1.38)[step]
  else:
   grit=(1 if hit%2 else -1)*(.68+.82*s.load)
   s.tx=sign*grit;s.ty=-grit
   s.pressure=1.33+.04*grit;s.pointer=-47+2.3*grit
  return s
 s.phase='碎穿';s.event='碎穿起帧' if k==0 else '出画' if k==n else ''
 s.dist=s.z**1.64
 s.shard=1+(1.26,1.54,1.8)[i]*s.z**1.5
 s.lens=(1.12,1.079,1.041,1.019,1.008,1,1)[k]
 kick=(-.78,.46,-.23,.13,-.061,0,0)[k]
 s.x=sign*mag*kick*.65;s.y=mag*kick;s.angle=-sign*deg*kick
 s.tx=kick*4;s.ty=(-17,-24,-21,-17,-14,-12,-12)[k]
 s.sx=(1.038,1.015,.992,.988,.993,1,1)[k];s.sy=(1.1,1.042,1,1,1,1,1)[k]
 s.pointer=(-59,-55,-47,-45,-48,-49,-49)[k];s.pressure=(1.57,1.52,1.42,1.365,1.4,1.4,1.4)[k]
 s.lean=-.093*s.z;s.power=1.4+.22*s.z
 if i==2:
  s.ty=(-8,36,49,54,55,55)[k];s.sx=(1.038,1.017,1.007,1.003,1,1)[k]
  s.sy=(1.10,1.03,1,.983,.967,.96)[k];s.lean=-.076*(1-s.z)
  s.power*=1-s.z**2
  s.angle*=.44;s.x*=.6;s.y*=.5
 return s

