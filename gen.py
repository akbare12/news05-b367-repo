from PIL import Image, ImageDraw, ImageFont
import math, random
W=H=1024
img=Image.new('RGB',(W,H),(243,234,216)); d=ImageDraw.Draw(img)
SER='/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf'
SAN='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
REG='/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'
def F(p,s): return ImageFont.truetype(p,s)
def wrap(t,f,mw):
    out=[]; cur=''
    for w in t.split():
        x=(cur+' '+w).strip()
        if d.textlength(x,font=f)<=mw: cur=x
        else: out.append(cur); cur=w
    if cur: out.append(cur)
    return out
def txt(x,y,t,f,c=(20,20,20),mw=900,lh=None,anchor=None):
    lh=lh or int(f.size*1.18)
    for ln in wrap(t,f,mw):
        d.text((x,y),ln,font=f,fill=c,anchor=anchor); y+=lh
    return y
def pill(x,y,t,c):
    f=F(SAN,9); w=d.textlength(t,font=f)+12
    d.rounded_rectangle([x,y,x+w,y+15],7,fill=c); d.text((x+6,y+2),t,font=f,fill=(255,255,255)); return x+w+4
def scene(x,y,w,h,kind,seed):
    r=random.Random(seed)
    skies=[(135,180,215),(240,190,120),(90,120,170),(200,160,140),(110,170,160),(70,90,130)]
    sky=skies[seed%len(skies)]; d.rectangle([x,y,x+w,y+h],fill=sky)
    d.ellipse([x+w*0.72,y+6,x+w*0.72+28,y+34],fill=(255,220,90))
    # ground / skyline
    d.rectangle([x,y+h*0.72,x+w,y+h],fill=(70,95,70))
    for i in range(7):
        bx=x+6+i*w/7; bh=r.randint(int(h*0.25),int(h*0.55))
        d.rectangle([bx,y+h*0.72-bh,bx+w/9,y+h*0.72],fill=(45+r.randint(0,40),55,80))
        for wy in range(3):
            d.rectangle([bx+4,y+h*0.72-bh+6+wy*12,bx+10,y+h*0.72-bh+12+wy*12],fill=(255,230,140))
    cx,cy=x+w/2,y+h*0.48
    if kind=='missile':
        d.polygon([(x+15,y+h-12),(cx,cy-18),(cx+14,cy-4)],fill=(220,60,40))
        d.line([x+15,y+h-12,cx,cy],fill=(255,255,255),width=4)
        for i in range(5): d.ellipse([cx-8+i*9,cy+8+i*4,cx+8+i*9,cy+24+i*4],fill=(240,140,50))
    elif kind=='vote':
        d.rectangle([cx-38,cy-8,cx+38,cy+34],fill=(250,250,245),outline=(30,30,30),width=2)
        d.rectangle([cx-18,cy-14,cx+18,cy-8],fill=(30,30,30))
        for i,c in enumerate([(220,50,50),(50,120,220),(50,180,90)]):
            d.ellipse([cx-30+i*24,cy-42,cx-12+i*24,cy-24],fill=c)
    elif kind=='jet':
        d.polygon([(cx-55,cy+10),(cx+55,cy-18),(cx+20,cy+14),(cx-10,cy+30)],fill=(230,235,240),outline=(40,40,60))
        d.polygon([(cx-5,cy),(cx-35,cy+34),(cx+8,cy+16)],fill=(180,190,205))
    elif kind=='fire':
        for i in range(9):
            fx=x+15+i*(w-30)/8; fh=r.randint(25,int(h*0.55))
            d.polygon([(fx,y+h*0.78),(fx+10,y+h*0.78-fh),(fx+20,y+h*0.78)],fill=(240,110,30) if i%2 else (250,190,40))
    elif kind=='mine':
        d.polygon([(x+10,y+h*0.78),(cx,y+12),(x+w-10,y+h*0.78)],fill=(130,105,80))
        d.rectangle([cx-18,cy+8,cx+18,y+h*0.78],fill=(35,25,20))
    elif kind=='coin':
        d.ellipse([cx-34,cy-34,cx+34,cy+34],fill=(245,180,40),outline=(160,110,10),width=4)
        d.text((cx,cy),'B',font=F(SAN,42),fill=(120,80,0),anchor='mm')
        d.line([x+12,y+h-14,cx-20,cy+22,cx+10,cy+34,x+w-14,y+16],fill=(200,40,40),width=4)
    elif kind=='power':
        d.line([cx,y+8,cx,y+h*0.8],fill=(40,40,40),width=5)
        d.line([cx-42,y+24,cx+42,y+24],fill=(40,40,40),width=4)
        d.polygon([(cx+8,y+18),(cx-14,cy+18),(cx+2,cy+18),(cx-8,y+h*0.78),(cx+24,cy+2),(cx+6,cy+2)],fill=(255,215,0))
    elif kind=='ship':
        d.polygon([(x+18,cy+22),(x+w-18,cy+22),(x+w-38,cy+44),(x+38,cy+44)],fill=(60,70,90))
        d.rectangle([cx-8,cy-24,cx+8,cy+22],fill=(90,100,120))
        d.rectangle([x,y+h*0.78,x+w,y+h],fill=(40,110,170))
    elif kind=='people':
        for i in range(5):
            px=x+24+i*(w-48)/4
            d.ellipse([px-9,cy-22,px+9,cy-4],fill=(235,190,150))
            d.rectangle([px-11,cy-3,px+11,cy+34],fill=[(180,50,50),(50,90,180),(40,150,90),(230,170,40),(120,70,170)][i])
    else:
        d.rectangle([cx-42,cy-26,cx+42,cy+34],fill=(245,245,240),outline=(40,40,40),width=2)
        d.polygon([(cx-48,cy-26),(cx,cy-52),(cx+48,cy-26)],fill=(170,50,45))
    d.rectangle([x,y,x+w,y+h],outline=(30,35,45),width=2)
# masthead
d.rectangle([0,0,W,116],fill=(13,38,66))
d.rectangle([0,0,14,116],fill=(198,40,40))
txt(28,10,'THE WORLD IN ONE PAGE',F(SER,34),(255,255,255),620,38)
txt(28,54,'31 stories  •  13 pictured  •  sources + status on every card',F(REG,15),(190,215,240),620,19)
txt(1000,12,'Saturday',F(SER,30),(255,210,90),320,34,anchor='ra')
txt(1000,48,'5 December 2026',F(SER,27),(255,255,255),340,32,anchor='ra')
txt(1000,84,'GLOBAL EDITION',F(SAN,12),(170,200,230),300,15,anchor='ra')
d.rectangle([0,116,W,142],fill=(198,40,40))
txt(14,121,'TICKER  Kyiv barrage  •  Gambia votes  •  Fort Hood 1961 first  •  Hormuz claim  •  Fujian 26  •  Reko Diq hostages',F(SAN,13),(255,255,255),1000,16)
kpis=[('1.15M','Gambia voters'),('123','drones Kyiv'),('25','cruise missiles'),('26','Fujian dead'),('5 + ~30','Reko Diq'),('1961','Fort Hood first'),('3rd','Riyadh night')]
for i,(a,b) in enumerate(kpis):
    x=i*W/7; d.rectangle([x+3,146,x+W/7-3,192],fill=(255,251,238),outline=(180,160,120))
    d.text((x+W/14,150),a,font=F(SAN,21),fill=(160,30,30),anchor='ma')
    d.text((x+W/14,174),b,font=F(REG,10),fill=(60,60,60),anchor='ma')
heroes=[
 (1,'EUROPE · WAR','Kyiv barrage: 123 drones, 25 missiles, 4 killed','WHY: Overnight scale shows air defence stretched; Kaniv dam hit is a CLAIM, traffic closed.','CONFIRMED','Reuters / AP','missile'),
 (2,'AFRICA · VOTE','Gambia votes: Barrow seeks 3rd term, 1.15M voters','WHY: Marble voting, 7 candidates — a test of democratic turnover in West Africa.','CONFIRMED','AP / BBC','vote'),
 (3,'AMERICAS · JUSTICE','Fort Hood: Hasan firing squad set 1pm CST','WHY: First US military execution since 1961, scheduled — not yet carried out; 2009 attack killed 13.','CONFIRMED','AP / Reuters','building'),
]
for i,(n,kick,head,why,status,src,kind) in enumerate(heroes):
    x=8+i*340; y=198; w=328; h=238
    d.rectangle([x,y,x+w,y+h],fill=(255,252,242),outline=(120,110,90),width=2)
    scene(x+6,y+6,w-12,104,kind,10+i*7)
    d.ellipse([x+10,y+10,x+42,y+42],fill=(198,40,40)); d.text((x+26,y+26),str(n),font=F(SAN,17),fill=(255,255,255),anchor='mm')
    txt(x+8,y+114,kick,F(SAN,10),(160,30,30),w-16,12)
    yy=txt(x+8,y+128,head,F(SER,18),(15,25,45),w-16,21)
    txt(x+8,yy+2,why,F(REG,11),(55,55,55),w-16,14)
    pill(x+8,y+h-20,status,(30,130,70) if status=='CONFIRMED' else (200,130,20))
    txt(x+118,y+h-18,src,F(REG,10),(90,90,90),180,12)
cards=[
 (4,'MIDDLE EAST','Riyadh: missile downed, 3rd night','REPORTED','Reuters','missile'),
 (5,'HORMUZ','US F-16 down off Oman; pilot rescued','CLAIM','AP','jet'),
 (6,'ASIA · FIRE','Fujian tunnel truck fire kills 26','CONFIRMED','Xinhua/AP','fire'),
 (7,'ASIA · MINE','Reko Diq attack: 5 killed, ~30 hostages','REPORTED','Reuters','mine'),
 (8,'MARKETS','Bitcoin $41–45k range, below $50k','REPORTED','Bloomberg','coin'),
 (9,'EUROPE · POWER','Ukraine all-day power cuts after strikes','CONFIRMED','Reuters','power'),
 (10,'DIPLOMACY','Doha Forum opens; Iran/US stalemate','REPORTED','Al Jazeera','people'),
 (11,'HORMUZ · SEA','Tankers hit / fire off Fujairah, UAE','REPORTED','Reuters','ship'),
 (12,'EUROPE · BLAST','Sarov explosion: 5 dead, radiation normal','REPORTED','AP','fire'),
 (13,'AMERICAS','Waltz named White House press secretary','REPORTED','AP / Reuters','people'),
]
for i,(n,kick,head,status,src,kind) in enumerate(cards):
    col=i%5; row=i//5; x=8+col*204; y=444+row*132; w=196; h=124
    d.rectangle([x,y,x+w,y+h],fill=(255,252,242),outline=(150,140,115))
    scene(x+4,y+4,w-8,52,kind,30+i*5)
    d.ellipse([x+7,y+7,x+29,y+29],fill=(13,38,66)); d.text((x+18,y+18),str(n),font=F(SAN,11),fill=(255,255,255),anchor='mm')
    txt(x+6,y+59,kick,F(SAN,8),(160,30,30),w-12,10)
    yy=txt(x+6,y+70,head,F(SAN,11),(20,25,40),w-12,13)
    pill(x+6,y+h-18,status,(30,130,70) if status=='CONFIRMED' else (200,130,20) if status=='REPORTED' else (170,60,160))
    txt(x+92,y+h-16,src,F(REG,8),(90,90,90),100,10)
# bottom map left, ALSO right
d.rectangle([8,716,500,938],fill=(215,232,242),outline=(90,120,150),width=2)
txt(16,720,'WORLD MAP — pins match story numbers',F(SAN,11),(13,38,66),470,14)
# crude continents
for pts in [[(40,780),(120,760),(165,800),(130,860),(80,880),(45,835)],[(150,865),(190,855),(205,905),(170,930),(150,900)],[(235,770),(320,755),(360,790),(330,830),(260,825),(235,800)],[(255,835),(310,830),(330,885),(290,925),(260,885)],[(365,780),(460,770),(485,815),(430,855),(375,835)],[(420,875),(475,870),(485,910),(435,920)]]:
    d.polygon(pts,fill=(150,190,140),outline=(90,140,90))
pins=[(1,300,785),(2,245,870),(3,105,815),(4,345,825),(5,365,835),(6,445,815),(7,395,820),(10,355,840),(11,375,845),(12,325,775)]
for n,px,py in pins:
    d.ellipse([px-11,py-11,px+11,py+11],fill=(198,40,40),outline=(255,255,255),width=2)
    d.text((px,py),str(n),font=F(SAN,10),fill=(255,255,255),anchor='mm')
txt(16,918,'Pins: Kyiv · Gambia · Fort Hood · Riyadh · Hormuz · Fujian · Reko Diq · Doha · Fujairah · Sarov',F(REG,9),(50,70,90),480,11)
d.rectangle([508,716,1016,938],fill=(24,32,52))
txt(518,720,'ALSO TODAY — numbered briefs + sources',F(SAN,12),(255,210,90),490,15)
also=[
 '14 Hezbollah: Qassem protest campaign — REPORTED · Reuters',
 '15 Artex hackers claim; China denies — CLAIM · AP',
 '16 Farasan pier hit, limited damage — REPORTED · Reuters',
 '17 Kaniv dam hit claim; traffic closed — CLAIM · Kyiv officials',
 '18 F-16 pilot ejected, rescued by drone boat — CLAIM · US officials',
 '19 Gambia marble voting explained — CONFIRMED · BBC',
 '20 Gambia: 7 candidates on ballot — CONFIRMED · AP',
 '21 Reko Diq: 950+ people secured — REPORTED · Reuters',
 '22 Doha: Araghchi on Iran/US stalemate — REPORTED · Al Jazeera',
 '23 Sarov: radiation readings normal — REPORTED · AP',
 '24 Bitcoin: quantum / AI encryption fears — REPORTED · Bloomberg',
 '25 Ukraine grid strikes force cuts — CONFIRMED · Reuters',
 '26 Fujairah tankers: fire near Hormuz — REPORTED · Reuters',
 '27 Riyadh air defence, 3rd night running — REPORTED · Saudi media',
 '28 Fort Hood 2009 attack killed 13 — CONFIRMED · AP',
 '29 Kyiv: 25 cruise missiles in barrage — CONFIRMED · Reuters',
 '30 Doha Forum diplomacy opens — REPORTED · Al Jazeera',
 '31 Waltz press secretary pick reported — REPORTED · AP',
]
yy=740
for line in also:
    txt(518,yy,line,F(REG,10),(235,240,250),492,12); yy+=11
txt(518,yy+2,'DATE CHECK: Bolton 6 months, US jobs -6,000, Tunisia 23 dead = 4 Dec finals, left out of leads.',F(SAN,9),(255,190,120),492,11)
txt(518,yy+14,'DATE CHECK: Hormuz cause + Kaniv dam = CLAIM, not confirmed fact.',F(SAN,9),(255,190,120),492,11)
d.rectangle([0,944,W,1024],fill=(13,38,66))
txt(14,950,'HOW TO READ:  CONFIRMED = verified by officials/wires  •  REPORTED = credible reports, not fully verified  •  CLAIM = disputed assertion',F(SAN,11),(255,255,255),1000,14)
txt(14,970,'Sources on every card. Numbers are story IDs — map pins match. Scheduled events are labelled scheduled, never as already done.',F(REG,11),(190,215,240),1000,14)
txt(14,990,'Saturday 5 December 2026  •  31 stories  •  13 pictured (3 heroes + 10 cards)  •  KPI strip above',F(REG,11),(255,210,90),1000,14)
img.save('entry.png')
print('saved entry.png 1024x1024',img.size)
