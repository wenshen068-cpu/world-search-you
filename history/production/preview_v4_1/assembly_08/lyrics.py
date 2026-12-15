from check_local import *
from localqa import readcap
p=parts[6][3]
requests=[(1312,(345,302,948,485)),(1410,(622,195,974,415)),(1520,(409,355,977,482)),(1625,(265,40,940,250)),(1723,(221,329,879,560)),(1832,(624,508,1264,654)),(1925,(30,195,533,477)),(2030,(60,40,662,255))]
d=dict(requests);page=Image.new('RGB',(1340,1040),(20,25,45));drawer=ImageDraw.Draw(page)
for i,b in enumerate(readcap(p,818),1227):
 if i not in d:continue
 a=Image.fromarray(b[:,:,::-1]).crop(d[i]);a.thumbnail((650,226))
 k=[f for f,_ in requests].index(i);x=k%2*670;y=k//2*260
 drawer.text((x+6,y+3),f'F{i}');page.paste(a,(x,y+22))
page.save('words.png')
show(p,1227,[1388,1406],'arm',(630,52,1260,588),500,2)
show(p,1227,[1828,1832,1834,1836,1879,1880,1927,1937],'replay',None,315,4)
