"""Recreate both exports and run the decoded-frame and sample checks."""
from assemble import SRC,CLIP,DUAL,SS,sha,assemble
from paint import paint
from motion import FIRST,LAST
from verify import verify,BASE_SHA
from stills import make
if __name__=='__main__':
    assert SRC.is_file(),SRC
    assert sha(SRC)==BASE_SHA, 'A23 file differs from the reference conform'
    paint(list(range(FIRST,LAST+1)))
    assemble()
    verify()
    make()
    print(CLIP,DUAL,sep='\n')

