import numpy as np,subprocess as sp,pathlib,cv2
cv2.setNumThreads(1)
a=next(pathlib.Path('../../../v27_pack').rglob('*.mp3'))
for f in (717,8420):
 x=np.frombuffer(sp.check_output(['ffmpeg','-v','error','-threads','1','-i',str(a),'-vn','-af',f'atrim=start_sample={f*1470}:end_sample={(f+50)*1470}','-f','f32le','-']),'<f').reshape(-1,2).mean(1)
 z=np.abs(np.fft.rfft(np.lib.stride_tricks.sliding_window_view(np.pad(x,1024),2048)[::49]*np.hanning(2048)))[:,:320]
 im=cv2.applyColorMap(np.clip(40*np.log10(z.T[::-1]+.001)+135,0,255).astype('uint8'),cv2.COLORMAP_INFERNO)
 for i in range(50):
  im[:,30*i]=155
  cv2.putText(im,str((f+i)%100),(30*i,18),0,.45,(255,255,255))
 cv2.imwrite(str(f)+'.png',im)
