"""Rebuild base-model-sheet.jpg and cream/*.jpg from cutouts/*.png (real pixels only)."""
import os, numpy as np
from PIL import Image, ImageDraw, ImageFont
items=[('Closed box (3/4, deer lid)','cutouts/box-closed-3q.png'),('Open box, set in compartments','cutouts/box-open-set.png'),
       ('Fork','cutouts/fork.png'),('Spoon','cutouts/spoon.png'),('Knife (serrated)','cutouts/knife.png')]
CW,CH,LAB=380,520,44; cream=(246,241,230)
def checker(w,h):
    a=np.zeros((h,w,3),np.uint8)+255; yy,xx=np.mgrid[0:h,0:w]; a[((yy//16+xx//16)%2)==0]=(222,222,222); return Image.fromarray(a)
sheet=Image.new('RGB',(CW*5,(CH+LAB)*2+60),cream); d=ImageDraw.Draw(sheet)
F=ImageFont.truetype('/System/Library/Fonts/Helvetica.ttc',22); T=ImageFont.truetype('/System/Library/Fonts/Helvetica.ttc',30)
d.text((20,14),"Bambi's PRODUCT BASE MODEL — real pixels, cutouts only (no AI redraw). Top: transparent. Bottom: cream.",font=T,fill=(31,77,51))
for r,mode in enumerate('tc'):
    y0=60+r*(CH+LAB)
    for i,(lab,f) in enumerate(items):
        im=Image.open(f).convert('RGBA'); im.thumbnail((CW-90,CH-90))
        cell=checker(CW,CH).convert('RGBA') if mode=='t' else Image.new('RGBA',(CW,CH),cream+(255,))
        cell.alpha_composite(im,((CW-im.width)//2,(CH-im.height)//2))
        sheet.paste(cell.convert('RGB'),(i*CW,y0+LAB)); d.text((i*CW+14,y0+10),lab,font=F,fill=(20,39,28))
sheet.save('base-model-sheet.jpg',quality=88)
os.makedirs('cream',exist_ok=True)
for lab,f in items:
    im=Image.open(f).convert('RGBA'); bg=Image.new('RGBA',(im.width+120,im.height+120),cream+(255,)); bg.alpha_composite(im,(60,60)); bg.convert('RGB').save('cream/'+os.path.basename(f)[:-4]+'.jpg',quality=92)
