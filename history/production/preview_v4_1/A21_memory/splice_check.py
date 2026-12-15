"""Compare the release to exact frame numbers of every RGB source after YUV conversion."""
from make import *
def verify():
    info=json.loads((D/'sources.json').read_text('utf8'))
    result=[]
    for l,r,n in info['runs_inclusive']:
        assert sha(part(n))==info['sources'][part(n).name]
        args=['ffmpeg','-nostdin','-v','error','-threads','2','-ss',str(l/30),'-i',str(FULL),'-threads','2','-i',str(part(n)),'-filter_complex_threads','2','-filter_complex',f'[0:v]trim=end_frame={r-l+1},settb=1/30,setpts=N[a];[1:v]trim=end_frame={r-l+1},settb=1/30,setpts=N,format=yuv420p[b];[a][b]psnr=stats_file=-:shortest=1[comp]','-map','[comp]','-f','null','-']
        raw=sp.check_output(args).decode().splitlines()
        assert len(raw)==r-l+1
        data=[dict(x.split(':') for x in line.split()) for line in raw]
        low=min(data,key=lambda item:float(item['psnr_avg']))
        report=[n,l,r,l+int(low['n'])-1,float(low['psnr_avg'])]
        print(report,flush=True)
        result.append(report)
    with (QC/'splice_check.csv').open('w',newline='') as fp:
        writer=csv.writer(fp)
        writer.writerow(['edit_id','start','end','min_PSNR_frame','min_PSNR_dB'])
        writer.writerows(result)
    assert min(t[-1] for t in result)>39
if __name__=='__main__':verify()