from pathlib import Path
p=Path('sequence.py')
s=p.read_text()
s=s.replace('    return z,(px,py)', '''    # Set the brow/cheek registration of the four exposures around a continuous rise.
    # The drawing itself changes expression. Register only its vertical eye line.
    shift=-8.7*q(f,8323,8331)+17.4*(f>=8331)-11.7*q(f,8331,8339)+6*(f>=8339)-3*q(f,8339,8346)
    if abs(shift)>0.01:
        yy,xx=np.mgrid[333:509,738:980].astype('f')
        d=np.clip((116-np.abs(xx-867))/50,0,1)*np.clip((86-np.abs(yy-421))/47,0,1)
        d=d*d*(3-2*d)
        a=z.crop((738,316,980,529))
        m0=cv.remap(np.asarray(a.convert('RGBa')),xx-738,yy-316-shift*d,cv.INTER_CUBIC)
        z.paste(I.fromarray(m0,'RGBa').convert('RGBA'),(738,333))
    # Each cel needs a solid backing for the whole 5 x 88 caret. Enlarge the
    # near-side coiled hair only; the ear, moving eyes and pin stay registered.
    yy,xx=np.mgrid[230:455,944:1070].astype('f')
    kx=np.clip((71-np.abs(xx-998))/37,0,1)
    ky=np.clip((107-np.abs(yy-342))/49,0,1)
    w=kx*ky;w=w*w*(3-2*w)
    u=z.crop((944,230,1070,455))
    bun=cv.remap(np.asarray(u.convert('RGBa')),xx-944,yy-230-(yy-342)*.37*w,cv.INTER_CUBIC)
    z.paste(I.fromarray(bun,'RGBa').convert('RGBA'),(944,230))
    assert np.min(np.asarray(z.crop((993,298,998,386)))[:,:,3])>=250,f
    return z,(px,py)''')
s=s.replace("    a,e=734,876","    a,e=734,876\n    ink(d,806,52,('- %d s' % (44-sec)) if sec<44 else '0 s',19,V)")
s=s.replace("    elif f>=8418:sc.lyrics(b,f,[(8418,'Going')])","""    elif f>=8418:
        d=ImageDraw.Draw(b);ink(d,66,73,'Going',32,INK,'lm')
        d.rectangle((52,59,56,90),fill='#366967')
        d.rectangle((66,94,161,98),fill='#366967')
        d.rectangle((172,93,174,98),fill='#366967')""")
s=s.replace("    memory(b,z,f,9,s,(995,342),68)","""    # Underlay the original caret once the opaque hair is in place. During
    # entry it stays clipped, during departure it is revealed by the last cells.
    if 8285<=f<8360:
        ImageDraw.Draw(b).rectangle((993,298,997,385),fill=(156,106,247))
    memory(b,z,f,9,s,(995,342),68)""")
s=s.replace('dy=round(3*q','dy=round(3*q')
p.write_text(s)
