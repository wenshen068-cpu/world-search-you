import subprocess as sp
def first(f):
 from world import still
 return still(f).tobytes()
if __name__=='__main__':
 from multiprocessing import Pool
 with Pool(4) as p:
  ff=sp.Popen('ffmpeg -y -loglevel error -f rawvideo -pix_fmt rgb24 -s 1280x720 -r 30 -i - -c:v libx264 -preset veryfast -crf 13 -pix_fmt yuv420p trial.mp4'.split(),stdin=sp.PIPE)
  for data in p.imap(first,[*range(6221,6248),*range(6355,6386),*range(6478,6500)]):ff.stdin.write(data)
  ff.stdin.close();assert ff.wait()==0
