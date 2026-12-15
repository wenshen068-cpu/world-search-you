from scene import *
lrc=[l for l in Path('v27.lrc').read_text('utf8').splitlines() if '[02:57.350]'<=l<'[03:27.141]' and l.split(']')[-1] and l.startswith('[0')]
with open('vocals.csv','w',encoding='utf-8-sig',newline='') as fp:
 w=csv.writer(fp);w.writerow(['LRC','line','word','mix_est_F','mix_est_to_next_or_tail','display_trigger_F','line_display_end','note'])
 for j,(row,c,e) in enumerate(zip(lrc,cues,ends)):
  assert len(row.split(']')[1].split())==len(c)
  for t,f,h in zip(lines[j].split(),c,c[1:]+[e+1]):
   if f>6242:continue
   u={5321:5325}.get(f,f)
   z={5321:5366}.get(f,h-1)
   v={5458:5455,5723:''}.get(f,f)
   w.writerow([row[1:10],row.split(']')[1],t,u,z,v,{2:5475,12:6334}.get(j,e),{0:'LOVE slots / 5321 from empty 83',2:'EVERYWHERE 5455 / fragment 5472 / star 5476',6:'D09 unresolved word replaced by ellipsis',7:'fixed type / repeated stress',8:'fixed type / repeated stress',12:'91 / blank F6214-6226 / Each 6227 / one 6242'}.get(j,'mixed recording estimate')])
with open('keylinks.md','w',encoding='utf8') as fp:
 for s,k in zip(shots,keys):
  n=s['id'];fp.write('- '+n+'　'+' · '.join(f'[F{f}](keys/{n}/F{f}.png)' for f in k)+'\n')

