from build import *
mem=[(431,841),(1735,2044),(0,0),(0,0),(5070,5381),(5321,5681),(6221,6844),(7627,7914),(7915,8566)]
for i,point in [(2,3021),(3,3611)]:
 j=next(j for j,(_,l,e) in enumerate(shots) if l<=point<=e)
 mem[i]=(shots[j-1][1],shots[j+2][2])
mem[4]=(next(a for _,a,b in shots if a<=5167<=b),5381)
compare=[(0,121),(1431,1529),(3599,3732),(7214,7420),(8273,8460)]
def cut(name,ranges,dual=False):
 args=[];filters=[];pos=0;labels=[];index=[]
 for j,(l,h) in enumerate(ranges):
  n=h-l+1
  i=2*j if dual else j
  args.extend(['-ss',l/30,'-t',n/30,'-i',OUT])
  filters.append(f'[{i}:v]trim=end_frame={n},setpts=PTS-STARTPTS[v{j}]')
  filters.append(f'[{i}:a]atrim=end_sample={n*1470},asetpts=PTS-STARTPTS[a{j}]')
  if dual:
   args.extend(['-ss',l/30,'-t',n/30,'-i',A])
   filters.append(f'[{i+1}:v]trim=end_frame={n},setpts=PTS-STARTPTS[o{j}]')
   filters.append(f'[o{j}][v{j}]hstack,scale=1920:540:flags=lanczos[c{j}]')
  labels.append(f'[c{j}][a{j}]' if dual else f'[v{j}][a{j}]')
  index.append((pos,pos+n-1,l,h));pos+=n
 fc=';'.join(filters)+';'+''.join(labels)+f'concat=n={len(ranges)}:v=1:a=1[out][sound]'
 dst=D/(name+'.mp4')
 call(*args,'-filter_complex_threads',3,'-filter_complex',fc,'-map','[out]','-map','[sound]','-r',30,'-video_track_timescale',15360,'-movie_timescale',44100,'-c:v','libx264','-preset','veryfast','-threads',5,'-crf',13,'-pix_fmt','yuv420p','-c:a','aac','-b:a','320k','-movflags','+faststart',dst)
 vs,au=probe(dst);print(name,pos,vs['nb_frames'],au['duration'],flush=True)
 assert int(vs['nb_frames'])==pos and abs(float(au['duration'])-pos/30)<.001
 with (D/(name+'.csv')).open('w',newline='') as fp:
  w=csv.writer(fp);w.writerow(['in','out','global_start','global_end']);w.writerows(index)
def check():
 vs,au=probe(OUT)
 assert int(vs['nb_frames'])==8857 and vs['avg_frame_rate']=='30/1' and vs['width']==1280 and vs['height']==720
 assert all(float(r['start_time'])==0 and abs(float(r['duration'])-8857/30)<.001 for r in (vs,au))
 pts=json.loads(sp.check_output(['ffprobe','-v','error','-select_streams','v','-show_entries','packet=pts','-of','json',OUT]))['packets']
 assert sorted(t['pts'] for t in pts)==list(range(0,8857*512,512))
 audio=lambda p:call('-i',p,'-map','0:a','-c','copy','-f','hash','-').decode().strip()
 assert audio(OUT)==audio(A)
 print('Verified A19 AAC',audio(A),flush=True)
 dest=D/'QA_516';dest.mkdir(exist_ok=True)
 keys={int(f):s for s,l,h in shots for f in np.linspace(l,h,6).round()}
 assert len(keys)==516
 v=cv.VideoCapture(str(OUT));n=0
 with (D/'keys.csv').open('w',newline='') as fp:
  w=csv.writer(fp);w.writerow(['shot','frame','file'])
  while v.grab():
   if n in keys:
    im=v.retrieve()[1];path=dest/f'{keys[n]}_F{n:04}.png'
    path.write_bytes(cv.imencode('.png',im,[cv.IMWRITE_PNG_COMPRESSION,1])[1].tobytes())
    w.writerow([keys[n],n,path.name])
   n+=1
 assert n==8857
 print('decoded',n,flush=True)
 (D/'technical.json').write_text(json.dumps(dict(frames=n,shots=len(shots),keys=len(keys),aac=audio(A),full=sha(OUT),pts_step=512),indent=2))
if __name__=='__main__':
 for x in sys.argv[1:]:
  if x=='check':check()
  if x=='vi':cut('A20_VI_F5198-6242',[(5198,6242)])
  if x=='mem':cut('A20_memories',mem)
  if x=='cmp':cut('A19_A20_compare',compare,True)


