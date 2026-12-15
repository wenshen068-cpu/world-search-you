from sixth import *
def record(f):
 k=1+(f>=5390)+(f>=5393)+(f>=5396)
 step,cell=phase(f)
 if f<5471:content='K'+str(k)
 elif f<5509:content='K4→桌脚'
 else:content='桌脚'
 angle=round(-17*(1-ease((f-5382)/17)),3) if f<=5470 else ''
 drop=load_at(f)
 t=dolly(f)
 s=1-.247*t
 vx=640 if f>=5480 else ''
 vy='' if f<5480 else cursor_y(f)
 tag='';row=''
 direct={5382:'深靛入画',5390:'抬睫 K2',5393:'抬睫 K3',5394:'时钟开启',5395:'I’m',5396:'抬睫 K4',5399:'星盘停稳',5400:'翻零点',5405:'searching',5410:'落名',5420:'for',5432:'第二句',5446:'for',5452:'you',5455:'巨字横开',5461:'满幅',5471:'首次入格',5476:'紫线快退',5480:'箭尖入场',5484:'I 变暖',5490:'can',5496:'see',5509:'you 原画',5514:'最重',5518:'开始退镜',5519:'回稳',5522:'in',5533:'退出完成',5534:'蘑菇接点'}
 if 5395<=f<=5431:row='I’M'+(' SEARCHING' if f>=5405 else '')+(' FOR' if f>=5420 else '')
 if 5432<=f<=5470:row='SEARCHING'+(' FOR' if f>=5446 else '')+(' YOU' if f>=5452 else '')+(' EVERYWHERE' if f>=5455 else '')
 if 5484<=f:row='I'+(' can' if f>=5490 else '')+(' see' if f>=5496 else '')+(' you' if f>=5509 else '')+(' in' if f>=5522 else '')
 if 5410<=f<=5470:tag='Argon / LAST_SEEN // 03:12:44'
 lw=round(1005+173*ease((f-5455)/6)) if 5455<=f<=5470 else ''
 caret=(.90,.82,.70,.49)[f-5476] if 5476<=f<=5479 else 0
 return [f,f-5382,round((f-5382)/30,6),f-5321,direct.get(f,''),content,row,tag,angle,lw,cell,step,640,round(413+(346+drop-413)*s,3),round(s*68,3),caret,vx,vy,drop,round(s,6)]
with open(OUT/'frames.csv','w',newline='',encoding='utf-8-sig') as fp:
 w=csv.writer(fp);w.writerow(['全局帧','独立版局部帧','局部秒','上下文局部帧','动作','图层','可读歌词','揭名文字','内环角度','巨字宽px','网格边长px','桌底权重百分数','星心X','星心Y','星高px','紫线强度','箭尖X','箭尖Y','下压px','相机倍率'])
 for i in range(5382,5535):w.writerow(record(i))
