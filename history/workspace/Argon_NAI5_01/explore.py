import runpy,sys,pathlib,json
p=pathlib.Path
m=runpy.run_path(str(p.home()/'Documents/MiniMax/MV-在生予我的今日/nai_draw.py'))
face='1girl, solo, anime, cat ears, purple hair, very long flowing wavy hair, thick asymmetrical bangs, ahoge, double hair bun, gold edged four-pointed star hair ornament on viewer right, heterochromia, pink eye on viewer left, golden eye on viewer right, dark purple high collar, star brooch, detached sleeves, gold trim, white frills, '
pose='upper body, three-quarter view, looking at viewer, gentle knowing smile, closed mouth, head fully in frame, both ears visible, centered, '
paper='limited palette, violet ink, indigo black ink, golden yellow ink, ivory paper, plain light background, no lettering'
uc='text, signature, watermark, logo, multiple views, multiple girls, extra ears, cropped head, faceless, blank eyes, 3d, photorealistic, blurry, bad anatomy, extra digits, extra limbs, nsfw'
styles={
'A':'copperplate engraving, intaglio, banknote illustration, intricate curved crosshatching following each lock of hair, fine tapered etched lines, white highlights cut into ink, clean luminous face',
'B':'art nouveau lithograph, celestial atlas, elegant whiplash curves, fine gold orbital arcs woven between locks of hair, delicate stars, ornamental pen and ink outlines, flat spot colors',
'C':'antique scientific illustration, technical pen drawing, fine stippling, delicate contour hatching, thin construction arcs and precise radial ticks behind the head, hand tinted etching, airy negative space',
'D':'risograph print, retro manga, bold graphic black ink shadows, purple halftone dots, coarse screen tones, angular white highlights, expressive brush strokes, offset spot color printing'}
def draw(tag,style,act=pose,seed=54100322,strength=2,bg=paper,extra=[],char=face):
 raise SystemExit('Exploration complete. Budget exhausted.')
 assert not list(p('raw').glob(tag+'_*.json'))
 args=['--no-style-ref','--char-ref','P1.jpg','--char-desc','character_mainoutfit','--char-strength',str(strength),'--prompt',style+', '+char+act+bg,'--uc',uc,'--size','832x1216','--steps','28','--seed',str(seed),'--tag',tag,'--budget','100','--call-ceiling','10','--out-dir','raw','--run']+extra
 if '--style-ref' in extra:args.remove('--no-style-ref')
 assert m['main'](args)==0
 r=json.loads(next(p('raw').glob(tag+'_*.json')).read_text(encoding='utf8'))
 assert r['anlas_delta'] in (0,5,10) and r['files']
if __name__=='__main__':
 for tag in sys.argv[1:]:draw(tag,styles[tag])


