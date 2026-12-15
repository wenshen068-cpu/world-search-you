from prepare import *
parts=[(6961,7012),(7013,7420),(7421,7605),(7606,7726),(7727,7831),(7832,7895),(7896,8039),(8040,8150),(8151,8271),(8272,8426)]
versions=[(7013,8272,'VIII_R1_Indoor'),(6961,8426,'VII_VIII_IX_R1_Indoor')]
def assemble():
 files='ffconcat version 1.0\n'
 for l,h in parts:
  video=f'part_{l}_{h}.mkv'
  n=int(sp.check_output(['ffprobe','-v','error','-select_streams','v:0','-count_packets','-show_entries','stream=nb_read_packets','-of','csv=p=0',video]))
  assert n==h-l+1,(l,h,n)
  files+=f"file '{video}'\nduration {(h-l+1)/30:.9f}\n"
 (out/'parts.ffconcat').write_text(files,encoding='ascii')
 cmd=['ffmpeg','-v','error','-xerror','-nostdin','-filter_threads','2','-threads','3','-f','concat','-safe','0','-i','parts.ffconcat','-i',str(v/'91/song.mp3')]
 for l,h,fn in versions:
  cmd.extend(['-map','0:v:0','-map','1:a:0','-vf',f'trim=start_frame={l-6961}:end_frame={h-6961+1},setpts=N/(30*TB),scale=out_color_matrix=bt709:out_range=tv,format=yuv420p','-af',f'atrim=start_sample={l*1470}:end_sample={(h+1)*1470},asetpts=PTS-STARTPTS','-r','30','-c:v','libx264','-preset','veryfast','-crf','13','-threads','4','-color_primaries','bt709','-colorspace','bt709','-color_trc','bt709','-c:a','aac','-b:a','256k','-ar','44100','-ac','2','-movie_timescale','44100','-video_track_timescale','44100','-movflags','+faststart','-y',fn+'.mp4'])
 sp.run(cmd,check=True)
if __name__=='__main__':assemble()
