from explore import *
inks='strictly limited palette, only three printing inks: solid midnight black, vivid violet and small accents of saffron yellow on warm cream paper. opaque matte colors, solid black shadows, no gradients, no text'
char=face.replace('anime, ','').replace('pink eye','magenta eye')
base='waist up portrait, medium shot, generous space above head, entire ahoge visible, turned slightly to the side, looking at viewer, subtle playful smile, '
tests={
'E':'{{{woodcut, linocut, relief print}}}, dramatic chiaroscuro, thick carved black shapes alternating with fine ivory cuts, sweeping carved parallel strands, graphic negative space, Japanese woodblock print',
'F':'{{{engraving, banknote, monochrome, hatching (texture)}}}, engraved portrait on a security certificate, curved guilloche patterns in the hair, a delicate circular astrolabe with concentric calibrated dials behind her, fine black linework, sparse hand applied color',
'G':'{{{art nouveau, decorative border, lithograph}}}, a tall antique celestial observation chart, intricate golden astrolabe halo framing her head, flowing whiplash hair interwoven with orbital lines, black sky filled with tiny cream stars, geometric rectangular ornamental border, elegant poster design',
'H':'{{{screen print, halftone, high contrast, limited palette}}}, bold experimental graphic design, diagonal cropped composition, black silhouette shadows, oversized violet halftone circles, staggered registration marks, modernist Japanese record sleeve, white cutouts'}
for k in sys.argv[1:]:draw(k,tests[k],base,3220431,1.1,inks,char=char)
