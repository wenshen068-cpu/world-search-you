from pathlib import Path
import subprocess as sp, csv, json, sys
from PIL import Image
D=Path(__file__).resolve().parent
for n,start,end in [('53',635,842),('54',842,1052),('57',1052,1227)]:
    if '--render' in sys.argv:
        args=['57/render.py'] if n=='57' else ['render.py',n]
        sp.run([sys.executable,'-X','utf8','-B',*args],cwd=D,check=True)
    root=D/n
    mp=root/(n+'.mp4')
    v,a=json.loads(sp.check_output(['ffprobe','-v','error','-count_frames','-show_streams','-of','json',str(mp)]))['streams']
    assert (v['codec_name'],v['width'],v['height'],v['pix_fmt'],v['r_frame_rate'],v['time_base'],int(v['nb_read_frames']))==('h264',1280,720,'yuv420p','30/1','1/15360',end-start)
    assert (a['codec_name'],a['sample_rate'],a['time_base'],a['duration_ts'])==('aac','44100','1/44100',(end-start)*1470)
    header=mp.read_bytes()[:65536]
    k=header.index(b'mvhd')
    assert int.from_bytes(header[k+16:k+20],'big')==44100
    with (root/'frames.csv').open(encoding='utf-8-sig') as h:
        rows=list(csv.DictReader(h))
    assert len(rows)==end-start
    for f,r in enumerate(rows,start):
        assert int(r['F'])==f and int(r['local'])==f-start
        assert int(r.get('sample_in',r.get('sample')))==1470*f
        if 'sample_out' in r:assert int(r['sample_out'])==1470*(f+1)
    files=sorted(root.glob('F*.png'))
    assert len(files)==6
    for p in files:
        assert start<=int(p.stem[1:])<end
        with Image.open(p) as im:
            assert im.format=='PNG' and im.size==(1280,720) and im.mode=='RGB'
            im.verify()
    print(n,len(rows),start*1470,end*1470,a['duration_ts'],[p.stem for p in files])
