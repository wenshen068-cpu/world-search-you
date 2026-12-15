from pathlib import Path
import os,sys,subprocess as sp,shutil,csv,json
sys.dont_write_bytecode=True
out=Path(__file__).resolve().parent
v=Path(r'./inputs/MV\world. search (you);')/'production/preview_v4_1'
c=Path(r'./inputs/ChatGPT\MV-world. search (you);')
m=c/'WSY_VII_Miniature_R1'
def cut(file,frame0,lo,hi):
    sp.run(['ffmpeg','-v','error','-nostdin','-threads','3','-i',str(file),'-filter_threads','2','-vf',f'trim=start_frame={lo-frame0}:end_frame={hi-frame0+1},setpts=PTS-STARTPTS,format=rgb24','-fps_mode','passthrough','-an','-threads','2','-start_number',str(lo),'-compression_level','1','-y',str(out/'src/%d.png')],check=True)
if __name__=='__main__':
    (out/'src').mkdir(exist_ok=True)
    sys.path.insert(0,str(v/'98'));from plates import palm,channels
    palm().save(out/'src/palm.png');(out/'src/channel.json').write_text(json.dumps(channels()))
    sys.path.insert(0,str(v/'A21_memory/late'));import tuft
    tuft.prepare().save(out/'src/crown.png')
    os.chdir(out)
    cut(m/'Plate_R4/Merge_R4_F6818-7050.mp4',6818,6961,7012)
    cut(v/'A21_memory_time/parts/08.mkv',7727,7727,7831)
    cut(v/'A21_memory_time/parts/09.mkv',8273,8273,8426)
    cut(v/'A21_memory/A21_I-IX_F0000-8856.mp4',0,7832,7867)
    for n,p in [(7013,m/'Plate_R4/F7013.png'),(8272,v/'96/keys/VIII-j/F8272.png')]:
        shutil.copyfile(p,out/f'src/{n}.png')
    print('ok')
