from verify import *
from meridian import approach,palm_mask,socket
from curl import head,lift,ZOOM
def readrgb(path):return np.array(I.open(path).convert('RGB'))
def dec(name,opts,fmt):
 return sp.check_output(['ffmpeg','-v','error','-threads','2','-filter_threads','1','-i',name,*opts,'-map','0:v','-pix_fmt',fmt,'-f','rawvideo','-'])
hraw=dec('h.mp4',['-vf','trim=start_frame=39,setpts=PTS-STARTPTS'],'yuv420p')
stride=1280*720*3//2
assert len(hraw)==stride*14
still=set(digest(hraw[i:i+stride]) for i in range(0,len(hraw),stride))
assert len(still)==1
a=readrgb('keys/VIII-j/F8272.png');b=readrgb('../95/keys/IX-1a/F8273.png')
assert np.array_equal(a,b)
def get(name,opts):return np.frombuffer(dec(name,opts+['-frames:v','1'],'rgb24'),np.uint8).reshape(720,1280,3)
delta=cv.absdiff(get('j.mp4',['-vf','trim=start_frame=357,setpts=PTS-STARTPTS']),get('../95/95.mp4',[]))
channels=[]
concat=np.vstack((pcm('j.mp4')[343*1470:358*1470],pcm('../95/95.mp4')[:15*1470]))
ref=pcm(song)[8258*1470:8288*1470]
for ch in (0,1):
 x,y=concat[:,ch].astype(float),ref[:,ch].astype(float)
 c=correlate(x,y,'full',method='fft')/np.linalg.norm(x)/np.linalg.norm(y)
 channels.append([int(c.argmax())-len(x)+1,float(c.max())])
assert all(k==0 and v>.98 for k,v in channels)
bottom=max(72+(62-letter(i,62,V).height)//2+letter(i,62,V).height-1 for i in 'PERFECTFLOWERFORME')
support=layer();socket(support,7601);join=int(np.count_nonzero((np.asarray(support)[:,:,3]>0)&(np.asarray(palm_mask())>100)))
pin=set(approach(n) for n in range(7592,7606))
assert bottom<146 and join and len(pin)==1
stats=dict(d7412_last_glyph_y=bottom,d7412_rule_y=146,f7601_wrist_socket_overlap_px=join,f7592_7605_pin=sorted(pin),h_zoom_xy=[ZOOM,ZOOM],h_lift=[lift(n) for n in range(7730,7743)],h7766_7779_unique_YUV=list(still),j8272_to_95_8273_src_diff_pixels=int(np.any(a!=b,axis=2).sum()),j_to_95_decoded_MAE=float(delta.mean()),j_to_95_audio_lag_corr=channels)
print(stats);Path('anchors.json').write_text(json.dumps(stats,indent=2))

