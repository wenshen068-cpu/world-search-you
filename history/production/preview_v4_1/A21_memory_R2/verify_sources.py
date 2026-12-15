from pack import *
for n,sub in [(1,'card'),(2,'dish'),(3,'dish')]:
 with (D/sub/'check'/f'motion{n}.csv').open() as fp:
  mismatches=[row['F'] for im,row in zip(frames(part(n),0,RUN[n][1]-RUN[n][0]),csv.DictReader(fp),strict=True) if hashlib.sha256(im.tobytes()).hexdigest()!=row['rgb_sha256']]
  print(n,len(mismatches),mismatches[:10])
for n,sub in [(4,'sill'),(5,'sill'),(8,'late')]:
 l,h=RUN[n]
 count=0
 for f,im in enumerate(frames(part(n),0,h-l),l):
  p=next((p for p in [D/sub/f'{f}.png',D/sub/f'F{f}.png'] if p.exists()),None)
  if p is not None:
   assert np.array_equal(np.asarray(im),np.asarray(Image.open(p).convert('RGB'))),f
   count+=1
 print(n,count)
assert sha(EIGHT).upper()=='D0B00FEDF67595B61E9A3622F98FAA05B0C879AAC54D0AA2EA2756989B3158EE'
assert sha(OUT)==json.loads((QC/'encode.json').read_text())['sha']
print('OK')
