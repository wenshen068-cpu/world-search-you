import render as r, numpy as np, csv,json
from pathlib import Path
from feed import phase,ribbon
def label(text,h,c,x,y):
 z=r.typeplate(text,h,c);a,b,d,e=z.getbbox()
 return [round(x-z.width/2)+a,round(y-z.height/2)+b,round(x-z.width/2)+d-1,round(y-z.height/2)+e-1]
data=[]
head=np.asarray(r.portrait())[0:145,119:366,3]>80
for f in range(3944,4113):
 a=r.angle(f)
 z,e=r.crown(f,410,258,a,r.angle(f-2)-a)
 p=np.asarray(z)[:,:,3]>60
 yy,xx=np.nonzero(p[90:235]&head)
 m,j,h=r.comb(f)
 ys=np.where(p[:,max(0,m-398):])[0]
 data.append([f,a,*e,xx.min()+392,xx.max()+392,np.nonzero(p)[0].min()+94,m,j,ys.min()+94-j if len(ys) and 3963<=f<=4032 else ''])
def save(name,cols,data):
 with open(name+'.csv','w',newline='') as fp:
  w=csv.writer(fp);w.writerow(cols.split());w.writerows(data)
save('crown','F angle x y head_L head_R top comb_x comb_y clearance',data)
print('contact',min(x[4] for x in data),max(x[5] for x in data),'top',min(x[6] for x in data),'gap',min(x[-1] for x in data if x[-1]!=''))
words=r.lyrics[7]['text'].split()
text=lambda t:round(r.fx.font(30).getlength(t))
right=74+text(' '.join(words[:-1])+' ')+text(words[-1])+8
rows=[]
for f in range(4043,4113):
 a=r.angle(f)
 p=label('PERFECT',42,r.W,884,62+round((a-24)*.4))
 q=label('FOR ME',46,r.V,886,148+r.seq(f,4101,-15,4103,3,4105,0)) if f>=4101 else None
 rows.append([f,*p,p[0]-max(right,729)-1,*(q or ['']*4),1160-q[2]-1 if q else '',300-q[3]-1 if q else '',q[1]-p[3]-1 if q else ''])
save('type','F PL PT PR PB me_gap FL FT FR FB ruler_gap match_gap vertical_gap',rows)
print(right,rows[0],rows[-12],rows[-1])
save('transport','F stock feed_delta apex1x apex1y apex2x apex2y load',[[f,phase(f),phase(f)-phase(f-1),*ribbon(f)[0][7],*ribbon(f)[0][19],ribbon(f)[1]] for f in range(4329,4431)])
