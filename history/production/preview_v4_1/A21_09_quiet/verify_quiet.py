from sequence import *
old=A.parent/'A21_09_paper_study'
newfile=D/'09_F8273-8426_lossless.mkv'
assert (old/'tiles.jsonl').read_bytes()==(D/'tiles.jsonl').read_bytes()
assert (old/'local/pup_sha.txt').read_bytes()==(C/'pup_sha.txt').read_bytes()
p=np.asarray(paper())[132:680,620:1240].copy()
p[298-132:386-132,993-620:998-620]=(156,106,247)
out={'motion_match':True,'same_dog_cache':True,'paper_matches':[]}
for f,im in enumerate(m.frames(newfile,0,153),8273):
    if f>=8414:
        a=np.asarray(im)[132:680,620:1240]
        assert np.array_equal(p,a),(f,np.abs(p.astype(int)-a).max())
        out['paper_matches'].append(f)
for n in ['09_context','09_clean','09_opening_compare']:
    assert m.ff('-i',D/(n+'.mp4'),'-map','0:a:0','-c','copy','-f','hash','-')==m.ff('-i',old/(n+'.mp4'),'-map','0:a:0','-c','copy','-f','hash','-')
out['identical_audio']=True
(D/'unchanged.json').write_text(json.dumps(out,indent=2))
print(out)