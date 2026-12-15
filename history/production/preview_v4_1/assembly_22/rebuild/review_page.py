"""Offline player built from the A22 shot index."""
from pathlib import Path
import json,csv,subprocess as sp,re
root=Path(__file__).resolve().parents[1]
shots=[]
for r in csv.DictReader((root/'qa/A22_shots.csv').open(encoding='utf-8-sig')):
 shots.append([r['shot'],int(r['global_first']),int(r['global_last']),[int(r['F%d'%i]) for i in range(1,7)]])
assert len(shots)==86
def render():
 page=(root/'rebuild/page.tpl').read_text(encoding='utf-8').replace('SHOT_DATA',json.dumps(shots))
 for ref in re.findall(r'(?:href|src|poster)="([^"]+)"',page):
  assert (root/ref).is_file(),ref
 for k,l,h,f in shots:
  for idx in f:assert (root/f'qa/frames/{k}_F{idx:04}.png').is_file()
 js=page.split('<script>')[1].split('</script>')[0]
 sp.run(['node','--check','-'],input=js,encoding='utf-8',check=True)
 (root/'index.html').write_text(page,encoding='utf-8')
if __name__=='__main__':render()

