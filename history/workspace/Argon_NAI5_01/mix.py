from explore import m,p,face,uc,json
from PIL import Image
dest=p('EFK_02')
dest.mkdir(exist_ok=True)
orig=m['build_body']
def build(a,prompt,neg,seed,refs):
 refs.insert(1,dict(refs[0],path=ref('K'),strength=w[2]))
 assert len(refs)==3
 return orig(a,prompt,neg,seed,refs)
m['main'].__globals__['build_body']=build
def ref(k):return str(next(p('raw').glob(k+'_*.png')))
prompt='{{copperplate engraving, woodcut, limited palette}}, elegant celestial atlas portrait, '+face+'waist up, three-quarter view, turning back to look at viewer with a sly gentle smile, closed mouth, both ears and ahoge in frame, windblown hair sweeping left, deep solid black shadow masses with narrow carved violet highlights, {{delicate parallel engraved lines following the curves of each violet hair lock}}, smooth ivory face, intricate etched ruffles, a single fine circular astrolabe dial with precise radial ticks behind her head, midnight black, rich violet, tiny touches of gold ink on warm ivory paper, borderless'
for tag,w in [('E1',(2.6,1.5,1.0)),('F2',(1.0,2.6,1.5)),('K3',(1.0,1.5,2.6))]:
 assert not list(dest.glob(tag+'*'))
 args=['--style-ref',ref('E'),'--style-strength',str(w[0]),'--char-ref',ref('F'),'--char-desc','character&style','--char-strength',str(w[1]),'--prompt',prompt,'--uc',uc+', speech bubble, letters, numbers, watermark, halftone dots, thick border, cropped ears, extra hair ornaments','--size','832x1216','--steps','28','--seed','3220431','--tag',tag,'--budget','45','--call-ceiling','15','--out-dir',str(dest),'--run']
 assert m['main'](args)==0
 r=json.loads(next(dest.glob(tag+'*.json')).read_text(encoding='utf8'))
 assert r['anlas_delta']==15 and len(r['refs'])==3
 Image.open(r['files'][0]).verify()
