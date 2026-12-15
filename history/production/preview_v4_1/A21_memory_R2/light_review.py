from metrics import *
a=list(csv.DictReader((QC/'frame_metrics.csv').open()))
v=cv.VideoCapture(str(OUT))
prev=0; peaks={}
for row in a:
 n,f,k=map(int,(row['memory'],row['global'],row['local']))
 assert v.grab()
 if k==0 or float(row['luminance_change_fraction'])>=.25 or k<len(a)-1 and float(a[k+1]['luminance_change_fraction'])>=.25:
  y=float(light(v.retrieve()[1]).mean())
  if float(row['luminance_change_fraction'])>=.25:
   print(n,k,f,round(abs(y-prev),5))
   peaks[k]=dict(frame=f,mean_change=round(abs(y-prev),6),internal=RUN[n][0]<f<=RUN[n][1])
  prev=y
(QC/'brightness.json').write_text(json.dumps(peaks,indent=2))
print(max((float(r['gold_pct']),r['global']) for r in a))
