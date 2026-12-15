from pack import *
for n,path in [(3,'dish/check/motion3.csv'),(4,'sill/check/motion.csv')]:
 with (D/path).open() as fp:
  mismatches=[j for j,(im,row) in enumerate(zip(frames(part(n),0,RUN[n][1]-RUN[n][0]),csv.DictReader(fp),strict=True),RUN[n][0]) if hashlib.sha256(im.tobytes()).hexdigest()!=row['rgb_sha256']]
 print(n,len(mismatches),mismatches[:10]);assert not mismatches
for f,im in enumerate(frames(part(8),26,32),7753):
 assert im.tobytes()==Image.open(D/'late'/f'F{f}.png').convert('RGB').tobytes()
print('OK')
