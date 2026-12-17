#!/usr/bin/env python3
"""Real-footage launch batch (Dec 17): 8 Woodsen-anatomy ads from the real IMG_5059/5060 clips and real product photos.
No AI footage. Run: python3 specs3/_gen.py && python3 tools/footage_ad.py specs3/*.json"""
import json, os
D = os.path.dirname(os.path.abspath(__file__))
R59, R60, P = 'out/real/IMG_5059.mov', 'out/real/IMG_5060.mov', 'out/real/photos/'
END = {'png': 'out/ready/endcard.png', 'dur': 2.8}

def clip(src, ss, dur, text=None, pos='top', size=84, zoom=0.03):
    return {'src': src, 'ss': ss, 'dur': dur, 'grade': True, 'zoom': zoom, **({'text': text, 'pos': pos, 'size': size} if text else {})}

def photo(name, dur, text=None, pos='top', size=84, zoom=0.07, crop=None):
    s = {'src': P + name, 'dur': dur, 'zoom': zoom, **({'text': text, 'pos': pos, 'size': size} if text else {})}
    if crop: s['crop'] = crop
    return s

OPEN60 = lambda t: clip(R60, 1.5, 3.0, t)          # lid already up, set in compartments, serrated knife visible
OPEN59 = lambda t: clip(R59, 18.6, 3.0, t)         # lid lifting -> open set
HOOK59 = lambda t, size=78: clip(R59, 0.0, 2.0, t, size=size)   # closed box, deer lid (hand enters after 2.0 s)
COMPOST = 'Composts in about 90 days\nin active compost.'

ADS = {
 'R01-h02-500years': [HOOK59('Plastic forks: up to\n500 years to break down.\nYour party: 4 hours.', 80),
     OPEN60('100 pieces of pure bamboo.'), photo('forks-fan.png', 2.2, 'No coatings.\nNo woody taste.'),
     photo('knives-diag.png', 2.0, 'Serrated knife.'), photo('plant.png', 2.4, COMPOST, size=70)],
 'R02-h47-110k': [photo('box-closed-hi.jpg', 2.2, "We've already replaced\n110,000 plastic utensils\nwith bamboo.", size=76, zoom=0.05),
     OPEN59('100% bamboo.\nNo coatings.'), photo('v-spoons.png', 2.0, 'No woody taste.'),
     photo('v-knives.png', 2.0, 'Splinter-free.'), photo('trio-big.png', 2.4, COMPOST, size=70)],
 'R03-h12-popsicle': [photo('spoons-fan.png', 2.2, 'Why does wood taste\nlike a popsicle stick?', zoom=0.06),
     OPEN60('100% bamboo.\nNo coatings.'), photo('spoons-3.png', 2.2, 'No woody taste.'),
     photo('v-forks.png', 2.0, 'Splinter-free.'), photo('knives-3.png', 2.2, 'Serrated knife.')],
 'R04-h27-partymath': [HOOK59('Birthday party math:'),
     OPEN59('One box. 100 pieces.'), photo('v-forks.png', 1.8, '50 forks.'), photo('v-knives.png', 1.8, '25 serrated knives.'),
     photo('v-spoons.png', 1.8, '25 spoons.'), photo('trio-big.png', 2.4, '100% bamboo. No coatings.\nNo woody taste.', size=70)],
 'R05-h08-goodrun': [photo('forks-fan.png', 2.2, 'Plastic forks had\na good run.', zoom=0.06),
     OPEN60('Meet the bamboo set.\n100 pieces.'), photo('forks-3.png', 2.0, 'Splinter-free.'),
     photo('knives-v.png', 2.0, 'Serrated knife.'), photo('plant.png', 2.4, COMPOST, size=70)],
 'R06-h45-lid': [clip(R60, 3.0, 2.2, 'Small change, big impact.\nPrinted inside the lid.', size=76, zoom=0.05),
     photo('box-open-hi.jpg', 2.6, '100 pieces of pure bamboo.', zoom=0.05),
     photo('trio-big.png', 2.2, 'No coatings.\nNo woody taste.'), photo('knives-diag.png', 2.0, 'Splinter-free.\nSerrated knife.'),
     photo('reallife-plate.png', 2.4, COMPOST, size=70, zoom=0.05)],
 'R07-cheap': [photo('box-trio.png', 2.2, "Disposable cutlery\nthat doesn't feel cheap.", zoom=0.06),
     OPEN59('100% bamboo.\nNo coatings.'), photo('forks-3b.png', 2.0, 'Splinter-free.'),
     photo('knives-diag.png', 2.0, 'Serrated knife.'), photo('reallife-plate.png', 2.4, 'No woody taste.', zoom=0.05)],
 'R08-h04-takeout': [HOOK59('Takeout came with a\nplastic fork again.\nHere\'s the swap.', 76),
     OPEN60('100 pieces of pure bamboo.'), photo('v-forks.png', 2.0, 'No coatings.\nNo woody taste.'),
     photo('v-knives.png', 2.0, 'Serrated knife.'), photo('plant.png', 2.4, COMPOST, size=70)],
}
for name, segs in ADS.items():
    json.dump({'out': name, 'outdir': 'out/ready', 'segments': segs, 'end': END}, open(os.path.join(D, name + '.json'), 'w'), indent=1)
print(len(ADS), 'specs')
