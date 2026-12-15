"""Rebuild the beat, camera, and force ledger directly from sound and animation."""
from sync_points import measure
from kinetics import motion,START,HIT,BREAK,END
from package import *
def ledger():
 m=measure()
 locks={6011:'低频起跑蓄势',6012:'中频起跑',6023:'高频先导',6024:'低频接触',6031:'中频抬升',6037:'中频峰值与低频碎穿',
 6047:'高频先导',6050:'低频接触',6057:'中频抬升',6063:'低中频碎穿',6074:'高频先导',6076:'低频接触',6082:'中频骤裂',6088:'高频碎穿',6089:'低频最高峰开口'}
 with (ROOT/'impacts_beat_sync.csv').open('w',encoding='utf-8-sig',newline='') as fi:
  wr=csv.writer(fi)
  wr.writerow(['全局帧','主片帧','专项帧','音轨采样点起','专项采样点起','对象','阶段','动作节点','声峰帧','混音瞬态','低频谱通量','帧内峰毫秒','中频谱通量','帧内峰毫秒','高频谱通量','帧内峰毫秒','低频能量','中频能量','高频能量',
   '起冲','接触','顿帧末','过载峰','碎穿起','出画','层倍率','本帧倍率增量','相机推近倍率','刚体倍率','飞散进度','X震px','Y震px','滚转deg','铅字X偏移','铅字Y偏移','铅字宽比','铅字高比','剪切','光标角deg','光标倍率','穿流时钟倍率','放射线数','阶梯裂次','原画保持'])
  prev=1
  for f,band in m.items():
   s=motion(f);i=s.intensity
   info=[START[i],HIT[i],HIT[i]+1,BREAK[i]-1,BREAK[i],END[i]] if 6018<=f<6094 else ['']*6
   vals=[s.speed,s.speed-prev if f>=6009 and f not in START and f!=6094 else 0,s.lens,s.shard,s.dist,s.x,s.y,s.angle,s.tx,s.ty,s.sx,s.sy,s.lean,s.pointer,s.pressure,s.flow]
   wr.writerow([f,f-5594,f-5985,(f-5559)*1470,(f-5985)*1470,'印床' if f<6018 else ('机阵','18号环','镜片')[i] if f<6094 else '纸面',s.phase,s.event,f if f in locks else '',locks.get(f,''),
    *[band[k] for k in ['bass','bass_ms','mid','mid_ms','high','high_ms','bass_rms','mid_rms','high_rms']],*info,*[round(x,6) for x in vals],(192,270,360)[i] if s.power else 0,s.stage,int(s.h==1)])
   prev=s.speed
if __name__=='__main__':ledger()

