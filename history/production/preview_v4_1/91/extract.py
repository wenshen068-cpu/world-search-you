exec(open('prepare.py').read().split('for i,g')[0])
for i,g in enumerate(list(p)[-5:]):
 for j,names in enumerate([['wall','base','rim'],['wrist_R','grip'],['wrist_L','knuckles'],['sleeve_L'],['sleeve_R'],[]]):
  b=I.new('RGBA',p.size)
  for l in g:
   if not j==5 and l.name not in names:continue
   if j==5 and l.name=='wall':break
   b.alpha_composite(l.topil(apply_icc=False).convert('RGBA'),(l.left,l.top))
  b.save(D/f'r{i}_{j}.png')

