"""Do not restart the old pursuit transition at F5484.
The R5_06 clean star-chart plate is visible on both sides of the hold.
Only F5505..5508 admit the wood, in 4 steps derived from the new walnut plate.
"""
from layers import *
RANGES=[(5505,5508)]
@cache(1)
def plates_new():
 here=os.getcwd()
 sys.path.insert(0,str(ROOT.parent/'WSY_Memory_Relight_R1'))
 import step6 as t
 os.chdir(here)
 n=ROOT/'qa/chart.npy'
 chart=np.load(n) if n.exists() else t.sourceA()[0]
 t.desk=np.array(I.open(ROOT/'qa/newTable.png').convert('RGB'))
 assert t.desk.shape==(720,1280,3)
 out={}
 for f,weight in zip(range(5505,5509),[.35,.65,.90,1.]):
  u=t.reveal(t.gridlaw[f],weight,chart)
  out[f]=t.composite(f,u)
 return out
def apply(f,rgb):
 z=plates_new()[f]
 # The progress track belongs to the final assembly.
 rgb[:689]=z[:689]
 return rgb
if __name__=='__main__':
 z=plates_new()
 for f,u in z.items():I.fromarray(u).save(ROOT/'qa'/f'g{f}.png')

