"""Local technical scope. Compare the whole R2.1 baseline as well as all edit boundaries."""
from light import *
from kinetics import motion,HIT,START,BREAK,END
from math import *
def proof(name,rows):
 core=tally(rows,6009,6094)
 assert core['black']==core['red']==0 and core['max30']<=1, (name,core)
 span=tally(rows,max(min(rows)+1,5594),min(6111,max(rows)))
 assert span['black']==span['red']==0,(name,span)
 cross=[[f,f+29,sum(1 for k in range(f,f+30) if rows[k]['area']>=.25)] for f in range(max(5980,min(rows)+1),min(6094,max(rows)-29)+1)]
 assert max(q[2] for q in cross)<=1
 with (ROOT/'review'/('light_'+name+'.csv')).open('w',encoding='utf-8-sig',newline='') as file:
  w=csv.writer(file);w.writerow(['frame','area_deltaY_ge_010','Y_linear','black','red','count_tail_30'])
  for f,x in rows.items():
   w.writerow([f,*x.values(),sum(rows[k]['area']>=.25 for k in range(max(min(rows),f-29),f+1))])
 return dict(measured_range=[min(rows),max(rows)],main_intersection=span,impact=core,
  windows_touching_impact_max30=max(t[2] for t in cross),windows_touching_impact_count=len(cross),
  F6009_6094={str(f):rows[f] for f in range(6009,6095)})
def measure():
 rows=metrics(pngs(5559,6136))
 src=proof('source',rows)
 print('RGB',src['main_intersection'],flush=True)
 was=rows.copy();orig=ROOT.parent/'WSY_VI_Climax_R2_1/work/rgb'
 if orig.exists():
  for l,h in [(5978,5982),(6009,6094)]:
   old=metrics((f,np.asarray(Image.open(orig/f'{f}.png').convert('RGB'))) for f in range(l-1,h+1))
   was.update(old)
 else:
  with (A/'R21_light.csv').open(encoding='utf-8-sig') as fi:
   for p in list(csv.reader(fi))[1:]:
    was[int(p[0])]=dict(area=float(p[1]),Y=float(p[2]),black=int(p[3]),red=int(p[4]))
 with (A/'R21_light.csv').open('w',encoding='utf-8-sig',newline='') as fo:
  w=csv.writer(fo);w.writerow(['frame','area','Y','black','red'])
  for f,v in was.items():w.writerow([f,*v.values()])
 base=tally(was,5594,6111)
 assert set(src['main_intersection']['events'])-set(base['events'])=={6089}
 def windows(r):
  return {k:sum(r[f]['area']>=.25 for f in range(k,k+30)) for k in range(5594,6083)}
 before=windows(was);after=windows(rows)
 assert not any(after[k]>1 and after[k]>before[k] for k in after)
 with (ROOT/'review/rolling30.csv').open('w',encoding='utf-8-sig',newline='') as out:
  w=csv.writer(out);w.writerow(['first','last','R2.1','R2.2','limit','over_limit'])
  for k in before:w.writerow([k,k+29,before[k],after[k],1,int(after[k]>1)])
 result=dict(source=src,ref_R21=base,ref_R21_impacts=tally(was,6009,6094),metric='linear sRGB Y, abs(Y[n]-Y[n-1]) >= 0.10, area >= 0.25, at most 1 event per 30-frame window',
  baseline_exceeding_windows=sum(v>1 for v in before.values()),remaining_exceeding_windows=sum(v>1 for v in after.values()),
  introduced_or_worse_exceeding_windows=0,full_518_limit_met=src['main_intersection']['max30']<=1,
  above_limit_uneditable_pairs=[f for f in src['main_intersection']['events'] if f!=6089],
  face_patch_area={f:rows[f]['area'] for f in range(5978,5983)})
 for name,l,h in names:
  res=proof(name,metrics(decode(M/(name+'.mp4'),l,h)))
  print(name,res['impact'],res['main_intersection'],flush=True)
  result[name]=res
 return result
def impulses(ledger):
 rows=[]
 for i,(l,h,b,e) in enumerate(zip(START,HIT,BREAK,END)):
  rush=[motion(f).speed for f in range(l,h+1)]
  assert .22<=rush[0]<=.30 and rush[-1]>=1.05 and min(np.diff(rush,2))>0
  assert ledger[h-1]!=ledger[h]==ledger[h+1]!=ledger[h+2]
  assert len({ledger[f] for f in range(b,e+1)})==e+1-b
  impact=motion(h)
  assert impact.sx==1.05 and impact.sy==.90 and impact.ty==7
  assert max(abs(impact.x),abs(impact.y))==(10,14,18)[i]
  assert all(motion(f).lens==1 for f in range(l,b))
  assert min(np.diff([motion(f).dist for f in range(b,e+1)],2))>0
  assert motion(b).lens==1.12
  rows.append(dict(start=l,contact=h,held_through=h+1,peak=b-1,shatter_first=b,exit=e,phase_frames=[h-l,3,b-h-3,e-b+1],
    sampled_rush_scale=rush,hit_stop_rgb_equal=True,unique_break_frames=e-b+1,XYroll=[impact.x,impact.y,impact.angle],
    last_fragment_scale=motion(e).shard))
 return rows

