#!/usr/bin/env python3
# Uso: python3 scripts/fondo-marca.py assets/img   → regenera assets/img/fondo-tirua-noche.webp (2400×1600) y fondo-tirua-noche-movil.webp (1080×1920).
# Fondo de marca Tirua: negro cálido, un halo ámbar tenue (luz de patio de noche), viñeta y grano fino. Sin fotos ni IA.
import numpy as np, sys
from PIL import Image
def hx(h): h=h.lstrip('#'); return np.array([int(h[i:i+2],16) for i in (0,2,4)],dtype=np.float32)
NEGRO, CALIDO, AMAR, NARANJA = hx('0A0907'), hx('120E0B'), hx('FFE57A'), hx('E39B4B')
def fondo(W,H,halos,semilla,out):
    rng=np.random.default_rng(semilla)
    y,x=np.mgrid[0:H,0:W].astype(np.float32); u=x/W; v=y/H; asp=W/H
    img=NEGRO+(CALIDO-NEGRO)*np.clip(1.15-v*0.9,0,1)[...,None]          # degradado vertical: más cálido arriba
    for cx,cy,r,col,a in halos:                                           # halos ámbar muy suaves
        d=np.sqrt(((u-cx)*asp)**2+(v-cy)**2)/r
        img+= (col-NEGRO)*(a*np.exp(-d**2*2.2))[...,None]
    dv=np.sqrt(((u-.5)*1.1)**2+((v-.45)*1.25)**2)                          # viñeta
    img*= np.clip(1-(dv**2)*0.9,0.35,1)[...,None]
    g=rng.normal(0,1,(H,W)).astype(np.float32)                            # grano de película, monocromo
    img+= (g*2.4)[...,None]
    img=np.clip(img,0,255).astype(np.uint8)
    Image.fromarray(img,'RGB').save(out,'WEBP',quality=88,method=6)
d=sys.argv[1]
fondo(2400,1600,[(.5,-.08,.7,AMAR,.2),(.88,1.0,.5,NARANJA,.13),(.08,.72,.42,AMAR,.05)],7,f'{d}/fondo-tirua-noche.webp')
fondo(1080,1920,[(.5,-.06,.62,AMAR,.2),(.82,1.0,.48,NARANJA,.13)],11,f'{d}/fondo-tirua-noche-movil.webp')
