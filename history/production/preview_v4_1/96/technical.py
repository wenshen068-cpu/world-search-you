"""96 production checks. All inputs outside this directory are read only."""
from render import *
from collections import Counter
import hashlib
def hashfile(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def digest(im):return hashlib.sha256(im.tobytes()).hexdigest()
def rows(p):return list(csv.DictReader(open(p+'.csv',encoding='utf-8-sig')))
def obj(n):return json.loads(Path(n+'.json').read_text('utf-8-sig'))
def key(f):
 return I.open('keys/'+shot(f)[1]+f'/F{f}.png').convert('RGB')
def check():
 result={}
 frames=rows('frames');ly=rows('lyrics');sync=rows('sync')
 assert len(frames)==1260 and len(sync)==44 and not any(int(r['lag']) for r in sync)
 result['sha256']=hashfile('96.mp4')
 assert result['sha256']==obj('probe')['sha256']
 result['minimum_correlation']=min(float(r['corr']) for r in sync)
 result['AAC_samples']=obj('probe')['streams'][1]['duration_ts']
 result['keys']=Counter(r['shot'] for r in frames if r['key'])
 assert len(result['keys'])==11 and set(result['keys'].values())=={6}
 sha=obj('source96')
 for f,r in enumerate(frames,7013):
  assert int(r['F'])==f and r['shot']==shot(f)[1]
  assert r['lyric']==shown(f) and r['word']==word(f)
  if r['key']:assert digest(key(f))==sha[str(f)]
 for i,(a,e) in enumerate(cues):
  expected=lyrics[i]['text']
  assert frames[e-7013]['lyric']==expected
  assert [frames[f-7013]['word'] for f in a]==expected.split()
 assert len(ly)==sum(len(l['text'].split()) for l in lyrics)==58
 result['v27_lines_words']=[len(cues),len(ly)]
 result['entry_mae']=float(np.abs(np.asarray(key(7013),dtype=float)-np.asarray(I.open('../91/keys/VII-d/F7012.png'))).mean())
 assert result['entry_mae']<.1
 ref=np.asarray(I.open('../92/keys/IV-a/F3371.png'))
 # Opaque pottery centre, latch hub and sill. Warm paper outside these marks differs.
 image=np.asarray(key(7080));checks={}
 for name,x,y,r,h in [('pot',413,451,505,536),('latch',201,274,265,286),('sill',10,540,350,620)]:
  checks[name]=int(np.count_nonzero(np.any(ref[y:h,x:r]!=image[y:h,x:r],2)))
 assert not any(checks.values()),checks
 result['92_changed_px']=checks
 assert pointer(7246)[:2]==(790,420)==pointer(7285)[:2]==pointer(7386)[:2]
 assert all(pointer(f)[0]==caliper(f) for f in range(7341,7361))
 assert all(approach(f)[:2]==(620,220) for f in range(7592,7606))
 assert all(approach(f)[:2]!=(620,220) for f in range(7541,7592))
 assert project(*tips[1])==(620,220)
 assert all(hashfile(n)==hashfile('../92/'+n) for n in ['body.png','tuft.png','rest.png'])
 src=I.open('../92/keys/IV-g/F3980.png').convert('RGB').crop((348,218,738,608))
 target=key(7779).crop((X,Y0,X+390,Y0+390))
 mask=np.asarray(rest())[:,:,3]==255
 mask[0:47,200:250]=False
 mask[470-Y0:,:]=False
 n=int(np.count_nonzero(np.any(np.asarray(src)[mask]!=np.asarray(target)[mask],axis=1)))
 assert n==0,n
 result['rest_opaque_px_above_470_except_right_tuft']=[int(mask.sum()),n]
 assert len(set(sha[str(i)] for i in range(7766,7780)))==1
 assert len(set(digest(frame(i).crop((382,585,897,650))) for i in range(7751,7763)))==1
 assert len(set(digest(frame(i).crop((0,0,1280,674))) for i in [7960,7980,7999,8020]))==1
 assert all(sha[str(i)]==sha['8272'] for i in range(8270,8273))
 assert np.all(np.asarray(key(8272))[520:524]==[25,30,48])
 result['exit_png']=hashfile('keys/VIII-j/F8272.png')
 if Path('../95/F8272.png').exists():result['95_reference_match']=hashfile('../95/F8272.png')==result['exit_png']
 result['tilt_deg_from_registered_axis']=axis['target']-axis['ref']
 # Verify unmodified registered head / eye pixels against opaque R42 K06.
 face=plate('K06_ACTOR');opaque=np.asarray(face)[172:353,506:660,3]==255
 diff=np.any(np.asarray(fx.clean(face))[172:353,506:660]!=np.asarray(key(7805))[188:369,551:705],2)
 result['opaque_face_changed_px']=int((diff&opaque).sum())
 assert not result['opaque_face_changed_px']
 states=obj('dial')
 assert all(s['sub']==103 for s in states if s['phase']=='full')
 assert states[18]['reduction']==.38 and states[18]['satRatio']==1.067 and states[25]['rotation']==5.75
 assert all(s['rotation']==5.75 for s in states[25:44])
 assert [playback.at(i).pitch for i in [7780,7782,7824,7826]]==[16,8,24,40]
 assert [playback.at(i).phase for i in range(7828,7832)]==['star_only']*2+['clear']*2
 # Clearance computed against actual actor alpha around the satellite disc and ring.
 gap=999
 with open('registration.csv','w',newline='') as fp:
  w=csv.writer(fp);w.writerow(['F','pose','phase','pitch','star','rotation','reduction','satRatio','sat_center_to_character_px'])
  for f in range(7780,7832):
   s=states[f-7780];p=playback.at(f);dist=''
   if 7798<=f<=7823:
    x,y=polar(640,333,298*s['satRatio'],s['satAngle']-90)
    d=cv.distanceTransform(np.uint8(np.asarray(actor(f))[:,:,3]<10),cv.DIST_L2,cv.DIST_MASK_PRECISE)
    dist=float(d[y-16,x-45]);gap=min(gap,dist)
   w.writerow([f,pose(f) if p.body!='off' else '',p.phase,p.pitch,p.star,s.get('rotation'),s.get('reduction'),s.get('satRatio'),dist])
 assert gap>19
 result['min_saturn_center_to_actor_px']=gap
 for stage in ['pre','post']:
  z=obj(stage)
  result[stage]={k:z[k] for k in ('black','red','events','max30','hold_peak')}
  result[stage]['peak_gold_pct']=max(g[1] for g in z['gold'].values())
  assert not z['red'] and not z['black'] and z['max30']<=1 and result[stage]['peak_gold_pct']<=2
 for i in range(7013,8273):
  assert 0<=i-7013<1260 and int(frames[i-7013]['sample_in'])==1470*i
 result['files']={p:hashfile(p) for p in ['../91/song.mp3','v27.lrc','../91/keys/VII-d/F7012.png','../92/raw.png','../86/try4/raw.png','rest.png','../83/anchors.json','../../art_fill_v4_1/repair_R1_3_42/map.csv','frames.csv','lyrics.csv','source96.json']}
 Path('technical.json').write_text(json.dumps(result,indent=2));print(json.dumps(result,indent=2))
if __name__=='__main__':check()
