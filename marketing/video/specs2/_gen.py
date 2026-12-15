import json
R59='out/real/IMG_5059.mov'; R60='out/real/IMG_5060.mov'
FORK='out/veo/veo06-fork-pull-a.mp4'; SPOON='out/veo/veo07-spoon-lift-a.mp4'; STICK='out/veo/veo08-craft-stick-a.mp4'; KNIFEV='out/veo/veo09-knife-lift-a.mp4'
KNIFE=[0.42,0.46,0.52,0.52]
NOTE='*Composts in ~90 days in commercial or home compost.'
def seg(src,ss,dur,text,**k):
    d={'src':src,'ss':ss,'dur':dur,'text':text,'pos':k.pop('pos','top')}
    if src.endswith('.mov'): d['grade']=True
    d.update(k); return d
END={'src':R60,'ss':4.0,'grade':True,'title':"Bambi's",'line':'100 pieces of pure bamboo','dur':2.5}
def write(name,segs,end=END):
    json.dump({'out':name,'segments':segs,'end':end},open(name+'.json','w'),indent=1)
def b04(name,hook,hookdur=1.6,size=100):
    write(name,[seg(R59,0.0,hookdur,hook,size=size),
      seg(R60,1.0,1.6,'ZERO PLASTIC.',size=100),
      seg(FORK,3.4,2.2,'50 FORKS.',size=100),
      seg(KNIFEV,4.7,1.4,'25 KNIVES.',size=100),
      seg(SPOON,4.5,2.2,'25 SPOONS.',size=100),
      seg(R60,9.8,2.2,'NO COATINGS.\nNO WOODY TASTE.',size=84)])
b04('B04-a','100 PIECES.')
b04('B04-c','Unboxing the plastic-free party.',2.2,84)
def b13(name,hook):
    write(name,[seg(R59,0.0,2.0,hook,size=80),
      seg(R60,0.8,3.5,'100 pieces of\npure bamboo.',size=84),
      seg(FORK,2.0,3.6,'No coatings.\nNo woody taste.',size=80),
      seg(KNIFEV,4.7,1.4,'Serrated knives.',size=80),
      seg(SPOON,3.0,5.0,'Splinter-free.\nComposts in\n~90 days.*',size=84)],
      dict(END,line='Switch sides. 100 pieces of pure bamboo.',note=NOTE,dur=3.0))
b13('B13-h01','Your party fork takes longer to leave than you do.')
b13('B13-h02','Wooden spoons have a flavor. Ours don’t.')
write('B01-a',[seg(STICK,2.0,2.4,'Why does wood taste like a popsicle stick?',size=80),
  seg(SPOON,3.6,2.6,'This one doesn’t.',size=92),
  seg(R60,2.4,2.2,'No woody taste.\nJust your food.',size=84),
  seg(FORK,2.4,3.2,'100% bamboo.\nNo coatings.',size=84)])
