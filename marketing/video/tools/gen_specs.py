#!/usr/bin/env python3
"""Write 9:16 ad specs (3 hooks per brief) for marketing/ad-research/BRIEFS.md into specs/."""
import json, os
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
R = 'refs/'; V = 'out/veo/'
def img(n, t, d=2.0, mv='in', z=1.10): return {'src': R + n + '.jpg', 'dur': d, 'move': mv, 'zoom': z, 'text': t}
def vid(n, t, ss, d=2.5, cx=0.5): return {'src': V + n + '.mp4', 'ss': ss, 'dur': d, 'cx': cx, 'text': t}
def end(line, src='box-02-closed-with-set-marble', d=2.5): return {'src': R + src + '.jpg', 'title': "Bambi's", 'line': line, 'dur': d}
B = {}
B['B01-taste'] = (['Why does wood taste\nlike a popsicle stick?', "Wooden spoons have a flavor.\nOurs don't.", 'POV: your soup stops\ntasting like a tree.'],
  lambda h: [dict(img('x', h, 2.2, 'in', 1.12), src='out/stills/craft-stick-sq.jpg'), vid('veo02-yogurt-spoon-lift', "This one doesn't.", 1.0, 2.5, 0.6),
             vid('veo02-yogurt-spoon-lift', 'No woody taste.\nJust your food.', 4.5, 2.5, 0.6), img('set-01-knife-fork-spoon', '100% bamboo.\nNo coatings.', 2.5, 'out')],
  end('100 pieces · 100% bamboo'))
B['B02-nothing-on-it'] = (["What's coating\nyour fork?", "Look closer.\nThat's just bamboo.", 'Look closer.'],
  lambda h: [img('fork-01-three-forks', h, 2.2, 'in', 1.35), img('fork-01-three-forks', 'Nothing.', 1.8, 'r', 1.35),
             vid('veo03-forks-hands-macro', '100% bamboo. No coatings.\nSplinter-free.', 2.0, 3.0, 0.45)],
  end('100 Forks · 100% bamboo', 'box-01-closed-with-set-white'))
B['B03-25-places'] = (['Hosting 25 people?', 'Your party, minus\nthe plastic pile.', 'The math for\n25 guests:'],
  lambda h: [img('box-05-open-set-inside', h, 2.0, 'in', 1.12), vid('veo04-dinner-fork-lift', 'One box =\n25 full place settings', 4.5, 3.0, 0.5),
             img('set-01-knife-fork-spoon', '+ 25 extra forks\nfor dessert', 2.5, 'out'),
             img('life-03-box-avocado-knives', 'Serrated knives. 100% bamboo.\nComposts in ~90 days.', 3.0)],
  end('The Set · 50 forks · 25 knives · 25 spoons', 'box-01-closed-with-set-white', 3.0))
B['B04-reveal'] = (['100 PIECES.', 'What $19.98\ngets you:', 'Unboxing the\nplastic-free party.'],
  lambda h: [img('box-04-angle-topdown', h, 1.6, 'in', 1.15), img('box-05-open-set-inside', 'ZERO PLASTIC.', 2.0, 'in', 1.12),
             img('fork-01-three-forks', '50 FORKS.'), vid('veo05-knives-studio-arc', '25 KNIVES.', 6.0, 2.0),
             img('spoon-01-three-spoons', '25 SPOONS.'), img('set-01-knife-fork-spoon', 'NO COATINGS.\nNO WOODY TASTE.', 2.2, 'out')],
  end('The Set · 100% bamboo'))
B['B05-which-composts'] = (['One of these composts\nin ~90 days.', 'Same job.\nVery different afterlife.', 'Pick the fork\nthat composts.'],
  lambda h: [dict(img('x', h, 3.0, 'in', 1.06), src='out/stills/compare-forks.jpg'), img('fork-01-three-forks', 'Guess which.', 2.5, 'in', 1.3),
             img('box-06-open-spoons-forks', 'No coatings.\nSplinter-free.', 2.5, 'in', 1.12)],
  end('100 Forks · 100% bamboo', 'box-01-closed-with-set-white'))
B['B06-splinter-free'] = (['Run your thumb\nalong it.', 'Sanded smooth.\nEvery spoon.', 'No splinters.\nNo coatings.'],
  lambda h: [img('spoon-02-three-spoons-alt', h, 2.5, 'in', 1.35), img('spoon-01-three-spoons', 'Smooth. Splinter-free.\n100% bamboo.', 3.0, 'u', 1.2)],
  end('100 Spoons · 100% bamboo'))
B['B07-15-cents'] = (['About 15¢\na piece.', '300 pieces\nfor $43.35.', 'Cheaper than you think.\nBetter than plastic.'],
  lambda h: [img('fork-01-three-forks', h, 2.2, 'in', 1.2), img('box-04-angle-topdown', '100% bamboo. No coatings.\nNo woody taste.', 3.0, 'in', 1.12),
             vid('veo01-box-marble-dollyin', '3 boxes,\nfree shipping', 5.0, 2.5, 0.42)],
  end('$14.45/box at 3 boxes · free shipping on 2+'))
B['B08-serrated'] = (['Bamboo knives.\nSerrated.', 'Yes, the bamboo knife\nis serrated.', 'Look at that edge.'],
  lambda h: [vid('veo05-knives-studio-arc', h, 2.0, 3.0), img('life-03-box-avocado-knives', 'For the avocado toast,\nnot the plastic pile.', 3.0)],
  end('100 Knives · 100% bamboo', 'box-03-front-flat-deer'))
B['B09-swaps'] = (['3 places plastic forks\nsneak into your week:', 'Plastic forks show up\nmore than you think:', 'Swap these 3\nplastic moments:'],
  lambda h: [img('life-01-dinner-plate-box', h, 2.2), vid('veo02-yogurt-spoon-lift', '1. Breakfast on the go', 1.0, 3.0, 0.6),
             img('life-03-box-avocado-knives', '2. The lunchbox', 3.0, 'l', 1.15), vid('veo04-dinner-fork-lift', '3. The party', 4.5, 3.0)],
  end('One box covers all three · composts in ~90 days', d=3.0))
B['B10-box'] = (['100 pieces of\npure bamboo', 'Small change.\nBig impact.', 'The box.'],
  lambda h: [vid('veo01-box-marble-dollyin', h, 4.8, 3.5, 0.42), img('box-05-open-set-inside', 'No coatings.\nNo woody taste.', 3.5, 'in', 1.15)],
  end('The Set · 100% bamboo'))
B['B12-pov'] = (["POV: you hosted 25 people\nand there's not one\nplastic fork in the trash",
                 "Me explaining the fork is\nbamboo and no, it doesn't\ntaste like wood",
                 'Me: hosts 25 people.\nAlso me: zero plastic\nin the trash.'],
  lambda h: [img('life-01-dinner-plate-box', h, 4.0, 'in', 1.12)],
  end("100% bamboo cutlery", 'box-01-closed-with-set-white', 3.0))
os.makedirs('specs', exist_ok=True); n = 0
for name, (hooks, body, e) in B.items():
    for tag, h in zip('abc', hooks):
        theme = 'green' if tag != 'b' else 'cream'
        json.dump({'out': f'out/ads/{name}-{tag}.mp4', 'theme': theme, 'shots': body(h), 'end': e}, open(f'specs/{name}-{tag}.json', 'w'), indent=1); n += 1
print(n, 'specs')
