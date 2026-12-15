from pathlib import Path
import sys
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parent))
from late.scene import *
cv.setNumThreads(1)
def sample(frames,name):
    im=I.new('RGB',(3*512,((len(frames)+2)//3)*288))
    for i,f in enumerate(frames):
        a=render(f,I.new('RGB',(1280,720)))
        a.save(HERE/f'{f}.png',compress_level=1)
        im.paste(a.resize((512,288),L),(i%3*512,i//3*288))
    im.save(HERE/name,quality=93)
if __name__=='__main__':
    sample([7759,7761,7763,7768,7774,7779,7785,7792,7798,7802,7806,7810],'sample8.jpg')
    sample([8289,8334,8359,8370,8378,8414],'sample9.jpg')
