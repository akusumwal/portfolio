# Makes the PDF portfolio (29 A4 pages) from the same photos as the website.
# 1. python3 build/pdf.py          (or: python3 build/pdf.py short, for the 16-page one with three projects)
# 2. python3 -m http.server   and open http://localhost:8000/build/pdf/ in Chrome
# 3. Print, Save as PDF. Paper size A4 landscape, margins none, background graphics on.
# To change words or pictures, edit the pages below. x, y, width and height are in millimetres.
import sys, os, re
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')); sys.path.insert(0, 'build')
from PIL import Image
from settings import NAME, EMAIL, LINKEDIN, SUB, linked, ASK
MAIL = f'<a href="mailto:{EMAIL}">{EMAIL}</a>'
LINK = f'<a href="{LINKEDIN}">{LINKEDIN.split("www.")[-1]}</a>'
IM='assets/img/'; ST='build/pdf/stills/'; OUT='build/pdf/o/'; os.makedirs(OUT,exist_ok=True)
C=dict(saar='#f3a712',table='#2350b8',cup='#cf2e1a',lamp='#f4b9b2',shelf='#bcc274',tree='#14583f',left='#ff7a2e',ink='#17191b',grey='#eceeee',white='#ffffff',night='#2b161b')
ON=dict(saar='#17191b',table='#fff',cup='#fff',lamp='#17191b',shelf='#17191b',tree='#fff',left='#17191b',ink='#fff',grey='#17191b',white='#17191b',night='#ffe6d3')
DPI=230
def pic(src,x,y,w,h,cap='',pos=(.5,.5),fit=False,bg=None,cls=''):
    m=Image.open(IM+src+'.webp'); m=m.convert('RGB') if m.mode!='RGBA' else m
    if m.mode=='RGBA': b=Image.new('RGB',m.size,bg or '#fff'); b.paste(m,(0,0),m); m=b
    r=w/h
    if not fit:
        W,H=m.size
        if W/H>r: n=H*r; a=(W-n)*pos[0]; m=m.crop((round(a),0,round(a+n),H))
        else: n=W/r; a=(H-n)*pos[1]; m=m.crop((0,round(a),W,round(a+n)))
    else:
        k=min(w/m.width,h/m.height); w,h=m.width*k,m.height*k
    t=round(w/25.4*DPI)
    if m.width>t: m=m.resize((t,round(t*m.height/m.width)),Image.LANCZOS)
    f=f"{src.replace('/','-')}-{round(x)}-{round(y)}-{round(w)}.jpg"; m.save(OUT+f,quality=88,subsampling=0)
    c=f'<figcaption>{cap}</figcaption>' if cap else ''
    return f'<figure class="{cls}" style="left:{x}mm;top:{y}mm;width:{w:.2f}mm"><img src="o/{f}" style="height:{h:.2f}mm">{c}</figure>'
def still(n,cx,base,w=None,h=None,bg='white',cap='',cw=40):
    m=Image.open(ST+n+'.webp'); r=m.width/m.height
    if w is None: w=h*r
    h=w/r; t=round(w/25.4*DPI)
    if m.width>t: m=m.resize((t,round(t/r)),Image.LANCZOS)
    b=Image.new('RGB',m.size,C[bg]); b.paste(m,(0,0),m); f=f'st-{n}-{bg}-{round(w)}.jpg'; b.save(OUT+f,quality=93,subsampling=0)
    s=f'<figure class="st" style="left:{cx-w/2:.2f}mm;top:{base-h:.2f}mm;width:{w:.2f}mm"><img src="o/{f}" style="height:{h:.2f}mm"></figure>'
    return s
def t(tag,x,y,w,s,cls=''): return f'<{tag} class="a {cls}" style="left:{x}mm;top:{y}mm;width:{w}mm">{s}</{tag}>'
def h(x,y,w,s,cls=''): return t('h2',x,y,w,s,cls)
def tx(x,y,w,*ps,cls=''): return t('div',x,y,w,''.join(f'<p>{p}</p>' for p in ps),cls)
def svg(src,x,y,w,cap,bold=False):
    m=re.search(r'<svg.*?</svg>',src,re.S)[0]
    return f'<figure style="left:{x}mm;top:{y}mm;width:{w}mm"><div class="fr{" pk" if bold else ""}">{m}</div><figcaption>{"<b>"+cap+"</b>" if bold else cap}</figcaption></figure>'
def facts(items,y=183,x=14,w=62): return ''.join(tx(x+i*(w+7),y,w,f'<b>{a}</b><br>{b}',cls='s') for i,(a,b) in enumerate(items))
P=[]; ALL=[]
# the short PDF keeps these pages of the long one: cover, about, SAAR, coffee table, shelf, contact
SHORT='short' in sys.argv; KEEP=[1,2,3,4,5,6,7,8,11,12,13,14,24,25,26,29]
def page(*parts,bg='white',name='',folio=True):
    ALL.append(1)
    if SHORT and len(ALL) not in KEEP: return
    n=len(P)+1
    f=f'<div class="folio"><span>{name}</span><span>{n}</span></div>' if folio else ''
    P.append(f'<section style="background:{C[bg]};color:{ON[bg]}">{"".join(parts)}{f}</section>')
def steps(items,y,bg,x0=14,w=269,hh=44,scale=1):
    k=w/len(items); o=''
    for i,(n,a,b,mw) in enumerate(items):
        o+=still(n,x0+k*i+k/2-3,y,w=mw*scale,bg=bg)+tx(x0+k*i,y+7,k-7,f'<b>{a}</b><br>{b}',cls='s')
    return o

# the line drawings are the ones on the SAAR page
src=open('build/pages.py').read(); ns={}
exec("from lib import *\nfrom settings import *\n"+src[src.index('def dia'):src.index("b='    <div class=\"figs first\"")],ns)
dias=lambda s:re.findall(r'<figure.*?</figure>',s,re.S)
ID,SO=dias(ns['IDEAS']),dias(ns['SOURCES'])

# ---------------- the pages
# 1 cover, which is also the contents
rows=[('saar','SAAR','saar',44,3),('table','Coffee table','tablel',44,12),('cup','Espresso cup','cups',None,17),('lamp','Wall sconce','lamp',None,21),('shelf','Bent wood shelf','shelf',44,24),('tree','Daily Tree','tree',None,27)]
if SHORT: rows=[(c,n,st,88,KEEP.index(pg)+1) for c,n,st,w,pg in rows if pg in KEEP]
s=t('h1',14,13,270,'I make objects that '+('fold, lift and bend.' if SHORT else 'fold, lift, stack, glow, bend and lean.')).replace('<h1 ','<h1 data-c ')
k=297/len(rows)
for i,(c,n,st,w,pg) in enumerate(rows):
    s+=f'<div class="a z0" style="left:{k*i:.2f}mm;top:98mm;width:{k+.1:.2f}mm;height:112mm;background:{C[c]};color:{ON[c]};padding:5mm 6mm;font-size:11pt;font-weight:620;display:flex;justify-content:space-between;align-items:flex-start"><span>{n}</span><span>{pg}</span></div>'
    s+=still(st,k*i+k/2+(4 if st in ('lamp','cups') else 0),201,w=w,h=None if w else 68 if st=='lamp' else 78,bg=c)
s+=tx(14,75,150,f'{NAME}<br>Product and Furniture Design portfolio, 2026',cls='lead')
page(s,folio=False)
# 2 about
page(h(14,14,130,'I think with my hands first, then the computer.'),
 tx(14,50,104,'I’m a second-year Product and Furniture Design student at London Metropolitan University. I go from sketch to CAD to something you can pick up, as fast as I can, because the object always tells me what I got wrong.',
 'I have also spent more than three years working front of house in hotels and hospitality. It taught me to listen to people, explain things clearly and stay calm when it gets busy.','I’m looking for experience in a furniture, product or interiors studio.'),
 pic('more/year1',133,14,150,111,'First-year work, on one table.'),
 tx(14,143,62,'<b>Contact</b><br>'+MAIL+'<br>'+LINK+'',cls='s'),
 tx(83,143,62,'<b>Shown</b><br>bulthaup Mayfair showroom, 2026. Winner, bulthaup Mayfair Award<br>London Met Atrium, 2026<br>End of Year 13 Exhibition, Dover, 2024',cls='s'),
 tx(152,143,62,'<b>Making</b><br>Timber and plywood<br>Mould making and slip casting<br>Sheet metal and rod<br>CNC routing, laser cutting, 3D printing<br>Machine sewing',cls='s'),
 tx(221,143,62,'<b>Computer</b><br>Rhino, Fusion 360, Blender<br>Photoshop, Illustrator, Premiere Pro<br>HTML, CSS, JavaScript',cls='s'),bg='grey',name=NAME)
def opener(id,title,lead,fx,*st,bg=None):
    page(t('h1',14,14,190,title),tx(14,14+27*(title.count('<br>')+1)+3,100,'<b>'+SUB[id]+'</b><br><span style="display:block;text-wrap:balance">'+ASK[id]+'</span>',cls='lead'),tx(14,14+27*(title.count('<br>')+1)+26,92,lead,cls='lead'),*st,facts(fx,y=178),bg=bg or id,name=re.sub('<.*?>',' ',title))
# SAAR
opener('saar','SAAR','A spice tray that sits in the drawer, then lifts out and comes with you to the hob.',
 [('Course','BA Year 2, Future Kitchen brief'),('When','September to December 2026'),('Result','Winner, bulthaup Mayfair Award'),('Made with','Rhino, Blender, hand-bent aluminium, 3D printing')],still('saar',193,164,w=172,bg='saar'))
page(pic('saar/exhibit-close',0,0,297,190),t('div',45,198.6,200,'<p>The working prototype: hand-bent aluminium, 3D-printed pots, real spices.</p>','s'),name='SAAR')
N='SAAR'
page(h(14,14,120,'The drawer has two valleys in it.'),tx(152,15,131,'bulthaup asked for something for the kitchen of the next 10 to 20 years. Their b3 drawer has a floor shaped like two Vs, each 95 mm wide. In the showroom the spices were loose glass jars, and nothing was made to be carried to the hob. In working kitchens, a colour or a label told you what was where.'),
 pic('saar/visit-drawer',14,50,64,62,'Showroom drawer'),pic('saar/visit-jars',82.3,50,64,62,'Showroom rack'),pic('saar/visit-kitchen',150.6,50,64,62,'Restaurant prep counter'),pic('saar/visit-knives',219,50,64,62,'Colour codes on the wall'),
 *[svg(ID[i],14+68.33*i,126,64,c,i==3) for i,c in enumerate(['Chopping board','Weighing tray','Utensil cradle','Spice tray: lift it once and every spice comes with you'])],name=N)
page(h(14,14,120,'So I looked at how India already carries things.'),tx(152,15,131,'The chai carrier holds each glass in a ring of wire. The Mumbai tiffin has a handle that folds out of the way. The dabbawalas who deliver those tiffins read a short code painted on each lid. Rings, a folding handle, coded lids. That became SAAR, which means “essence” in Hindi.'),
 *[svg(SO[i],14+91*i,48,87,c) for i,c in enumerate(['Chai carrier: a ring for each glass','Tiffin: a handle that folds','Dabbawala: a code on the lid'])],
 f'<div class="a" style="left:0;top:130mm;width:297mm;height:80mm;background:{C["saar"]}"></div>',
 tx(14,141,215,'“Great design but unfortunately it is unmanufacturable on CNC wire bending machines. It has to be made from smaller parts and fabricated.”','A wire-bending manufacturer, replying to my first drawing. They quoted £375 for one frame, so I split it into parts and built the prototype myself.',cls='q'),name=N)
page(h(14,14,150,'One impossible wire became four simple shapes.'),tx(180,15,103,'I drew five versions in one day. Most of the CAD was taking parts away: the outer rectangle went, then the rods underneath.'),
 *[still(n,cx,b,w=w,bg='saar')+tx(x,b2,62,f'<b>{a}</b><br>{d}',cls='s') for n,cx,b,w,x,b2,a,d in [
 ('saar1',43,88,46,14,104,'Spine × 1','264 mm of 3 mm rod. It carries the handle.'),('saar2',112,96,62,83,104,'Rings × 6','82 mm inside. Each one holds a pot by its rim.'),
 ('saar3',181,96,62,152,104,'Cradles × 3','Bent to the drawer’s double V, so the tray cannot slide.'),('saar4',250,96,62,221,104,'Handle × 1','Hooks over the spine and folds either way.')]],
 still('saaro',86,193,w=92,bg='saar'),tx(152,152,62,'<b>Pots × 6</b><br>79 mm across, about 150 ml each. Rounded inside, so spice does not collect in the corners.',cls='s'),tx(221,152,62,'<b>Lids × 6</b><br>Push-on, with a code on top and a tag underneath.',cls='s'),bg='saar',name=N)
page(h(14,14,120,'Bent by hand, on plywood rigs I cut for it.'),tx(152,15,131,'Hand bends drift, so I cut two rigs. One is the drawer’s profile and the other is a disc for the rings, so every cradle and every ring comes out the same. Small collars close the rings, a 3D-printed sleeve joins them to the spine, and oak blocks stop the handle.'),
 pic('saar/wire-test-3',14,48,64,66,'Finding the ring size'),pic('saar/wire-test-2',14,124,64,66,'First loop for the hinge'),pic('saar/frame',82,48,115,142,'The whole frame, with a handle that folds'),pic('saar/rings',201,48,82,66,'Six rings, joined in pairs'),pic('saar/first-fit',201,124,82,66,'First time all six pots went in'),name=N)
page(pic('saar/drawer-walnut',0,0,297,152,pos=(.5,.6)),h(14,160,130,'It fits with the drawer shut.'),tx(152,161,131,'The frame is 52 mm tall and 62 mm with the handle folded. The drawer allows 70. This is a render of two trays in a drawer with a walnut insert.'),name=N)
page(h(14,14,110,'Every lid has a code, and a tag you can tap.'),tx(14,50,105,'My first codes named the spice, H-1 for haldi, which only made sense for Indian cooking. Now the letter is the job the spice does in the pan, so the lids work for any cuisine.','An NFC tag inside the lid opens a refill page on your phone, with sets for six cuisines. <a href="https://akusumwal.github.io/saar/">Try the refill app</a>.'),
 ''.join(t('div',14+37*(i%3),122+26*(i//3),34,f'<p><b style="font-size:19pt;line-height:1.1">{a}</b><br>{b}</p>') for i,(a,b) in enumerate([('S-1','Seeds'),('G-2','Ground'),('C-3','Colour'),('H-4','Heat'),('A-5','Aromatic'),('B-6','Blend')])),
 *[pic(f'saar/app-{i}',133+51.5*(i-2),16,47,101.7,c) for i,c in [(2,'The Indian set'),(3,'My drawer'),(4,'Past refills')]],pic('saar/exhibit',133,130,150,58,pos=(.5,.3)),name=N)
page(h(14,14,120,'It won the bulthaup Mayfair Award.'),tx(14,50,112,'On 2 December 2026 the prototype was shown at The Future Kitchen in the bulthaup Mayfair showroom, and picked as the winner. A senior designer from bulthaup Mayfair presented the award.','Next, I would have the frame welded in stainless steel by a wire specialist, make the pots in steel with airtight lids, and put wood inside the lids so the tag can still be read through them.'),
 pic('saar/exhibit-island',145,14,138,172,'The showroom on the day'),pic('saar/hero',14,113,123,73,'Render: how it should look in steel'),name=N)
# TABLE
opener('table','Coffee<br>table','A coffee table whose top lifts up, for eating or working on the sofa.',
 [('Course','A-Level Design and Technology'),('When','2023 to 2024'),('Size','850 × 450 mm body. 450 mm high, 600 mm with the top up'),('Made with','Timber body, sapele and birch top, acrylic. Fusion 360, CNC, laser cutting')],still('tablel',196,166,w=176,bg='table'))
N='Coffee table'
page(pic('table/raised',0,0,297,190,pos=(.5,.6)),t('div',45,194.6,205,'<p>The client is a chef who wanted one table to do several jobs in a small room. Lifted, the top is 600 mm high and comes towards you, so you can eat or work on the sofa without bending over.</p>','s'),name=N)
page(h(14,14,120,'Each sketch went back to the client.'),tx(152,15,131,'The first ideas were too big. The client called one top huge, heavy and unnecessary, and they were right. Each round lost some bulk and kept what they liked.'),
 pic('table/sketch-5',14,48,60,88,'Too much going on'),pic('table/sketch-1',78,48,60,88,'Sliding tops, folding ends'),pic('table/sketch-2',142,48,60,88,'What the client liked, put together'),pic('table/sketch-4',206,48,77,106,'<b>The one we chose</b>',cls='pick'),
 tx(14,154,180,'“As much as I like the storage it is not a need.”','The client, once the table had legs. So the pull-out extension and the middle shelves went, and two drawers stayed.',cls='q'),name=N)
page(h(14,14,120,'The red circle is let into the wood.'),tx(152,15,131,'My client loves Bauhaus and Art Deco, so the side of a plain box got a circle, a square and some lines. They are laser-cut from acrylic other students had already used. A CNC router cut 3 mm pockets for them, so the plastic sits level with the timber.'),
 pic('table/cnc',14,48,82,136,'3 mm pockets, so the acrylic sits level'),pic('table/inlay',100,48,80,51.2,'Checking the fit'),pic('table/corner',184,48,99,136,'The brass handle at the end, the inlay on the front'),pic('table/acrylic',100,107.8,80,76.2,'Where the acrylic came from',pos=(.5,.3)),name=N)
page(h(14,14,130,'It had to hold 30&nbsp;kg. The&nbsp;lift held&nbsp;50.'),tx(152,15,131,'I tested the raised top with weights and everyday things. The lift arms, legs and drawer runners are bought in. I made the rest around them. The arms did not fit at first, so I routed a groove down each side and set in strips stained walnut. Next time the drawers will close flush.'),
 still('t5',62,150,w=94,bg='grey') if 0 else pic('table/lift',14,48,140,73,'Arms and gas strut'),pic('table/load',158,48,60,73,'Testing with a dumbbell'),pic('table/frame',222,48,61,73,'The sapele frame, clamped straight'),
 pic('table/sanding',14,133,66,56,'Drawer edges, 80 grit first'),pic('table/storage',84,133,70,56,'Space under the top'),pic('table/end',158,133,60,56,'The bracket I printed'),pic('table/carcass',222,133,61,56,'Dry fit, no glue yet',pos=(.5,.3)),name=N)
# CUP
opener('cup','Espresso<br>cup','A cylinder, a ball and a cone, slip-cast in plaster moulds.',
 [('Course','BA Year 1'),('When','2026'),('Made with','Rhino, 3D-printed master, three-part plaster mould'),('Finish','Sprayed white glaze')],still('cup',164,164,h=78,bg='cup'),still('cups',250,164,h=140,bg='cup'))
N='Espresso cup'
page(h(14,14,150,'I had to make the mould twice.'),tx(180,15,103,'Cups from the first mould came out with a weak handle. The second is cleaner, and round keys lock its three parts. With both running I could cast about four cups a day.'),
 *[still(n,14+53.8*i+23,85,w=w,bg='grey')+tx(14+53.8*i,91,48,f'<b>{a}</b><br>{d}',cls='s') for i,(n,w,a,d) in enumerate([('m1',21,'Master','3D printed, then sanded smooth.'),('m2',42,'Two halves','Poured one side at a time.'),('m3',40,'Base','A third part, for the recess underneath.'),('m5',40,'Slip','Liquid clay, five minutes, three times.'),('m6',50,'Cup','Out in one piece, handle and all.')])],
 pic('cup/plaster-setup',14,118,64,70,'Bedded in clay'),pic('cup/strapped',82,118,64,70,'Strapped shut for pouring'),pic('cup/moulds',150,118,133,70,'The second mould, with keys'),bg='grey',name=N)
page(h(14,14,120,'The handles kept falling off.'),tx(152,15,131,'The ball and cone were too heavy for the thin wall. I made them hollow, closed them by hand with a little slip, and added pin holes so air could get out in the kiln. The glazed test cups still broke at the handle, one below the ball and one where the ball meets the cup.'),
 pic('cup/casts',14,48,94,86,'Solid handles, too heavy'),pic('cup/greenware',112,48,85,86,'A whole cast, before firing'),pic('cup/glazed',201,48,82,86,'Glazed, but it lost its cone'),
 pic('cup/sponging',14,146,64,43,'Taking off the seam'),pic('cup/wheel',82,146,64,43,'Ready to glaze',pos=(.5,.35)),pic('cup/spray',150,146,64,43,'Spraying'),pic('cup/pair',218,146,65,43,'With its neighbour, which lost the handle'),name=N)
page(pic('cup/render',0,0,297,147),h(14,155,130,'The next cup gets a lighter handle.'),tx(152,156,131,'I would hollow out the ball and cone from the start, and leave more time for drying, because the mould, the cast and the glaze each took longer than I expected. Then colour. This is a render of the glazes I want to try.'),name=N)
# LAMP
opener('lamp','Wall<br>sconce','Nine painted discs around one bulb, for soft light at home.',
 [('Course','BA Year 1'),('When','2026'),('Stage','Working prototype, wall fixing still to solve'),('Made with','Sheet metal, steel rod, 3D-printed clips, paint')],still('lampon',212,186,h=186,bg='night'),bg='night')
N='Wall sconce'
page(h(14,14,120,'Card first, then sheet metal.'),tx(152,15,131,'Card is quick, so I could move a disc, stand back, and move it again until the gaps were right. Then each disc is cut on the shears and rounded on the belt sander. A 3D-printed clip grips two rods where they cross, and does all the joining.'),
 pic('lamp/card-front',14,48,49,82,'Card model'),pic('lamp/rods-bent',67,48,49,82,'Bending the frame'),pic('lamp/shears',120,48,78,82,'Square corners off first'),pic('lamp/sander',202,48,81,82,'Then round'),
 *[still(n,14+45*i+18,185,h=36,bg='white')+tx(14+45*i,188,42,a,cls='s') for i,(n,a) in enumerate([('lamp1','<b>Frame</b>'),('lamp2','<b>Clips and bulb</b>'),('lamp','<b>Nine discs</b>')])],pic('lamp/clips',150,142,133,46,'Behind the discs: bare metal, bent rod and a clip at every crossing',pos=(.5,.4)),name=N)
page(pic('lamp/final',14,14,78,168,'The finished lamp, in the workshop'),h(104,14,150,'It still needs a way onto the wall.'),tx(104,50,120,'The outside is painted by hand and the inside stays bare metal, so the light bounces off it and comes out round the edges. The back is left open for the wall, but the fixing is the part I have not solved. I would also paint the discs more smoothly.'),
 pic('lamp/render',104,80,179,102,'Render from my CAD file: how the light would fall on a wall'),name=N)
# SHELF
opener('shelf','Bent wood<br>shelf','Two bent pieces of walnut that slot together on the wall and come apart to fit in a box.',
 [('Course','BA Year 1'),('When','Autumn 2025'),('Stage','Prototype in walnut-faced wood'),('Made with','Laminated bending, walnut, plywood models. Rhino renders')],still('shelf',204,158,w=172,bg='shelf'))
N='Bent wood shelf'
page(h(14,14,125,'It started as one strip, bent into a loop.'),tx(152,15,131,'SCP’s Boxed Collection is made of things a customer can carry home the same day, in a standard 480 × 400 × 390 mm box, 10 to 50 made at a time. My first shelf was one strip with a loop for hats and scarves. The note I got back was “form over function”. The curve is open at the back, so a hat would fall straight out.'),
 f'<div class="a z0" style="left:0;top:130mm;width:297mm;height:80mm;background:{C["shelf"]}"></div>',
 pic('shelf/loop1',14,50,131,68,'First idea'),pic('shelf/ply-loop',152,50,131,68,'The same loop in bent plywood'),
 *[still(n,14+68.33*i+30,170-dy,w=w,bg='shelf')+tx(14+68.33*i,178,58,f'<b>{a}</b><br>{d}',cls='s') for i,(n,w,dy,a,d) in enumerate([('shelf2',50,0,'Bend','Thin sheets, glued and pressed round one curve.'),('shelf3',50,0,'Cut','Two matching pieces, slotted halfway through.'),('shelf4',58,0,'Slot','Turn one round. Each piece holds the other.'),('shelfp',56,0,'Pack','Pull them apart and they lie in the box.')])],name=N)
page(pic('shelf/made',14,14,176,92,'The walnut shelf I made, with the first loop model behind it',pos=(.3,.6)),pic('shelf/tins',197,14,86,92,'Trying the two pieces with a full tin on each',pos=(.5,.45)),
 h(14,121,120,'One shelf, four walls.'),tx(152,122,131,'Walnut is dark and warm, so it can take a strong colour behind it. One pressing gives both halves, which suits a company like SCP. The box also holds the screws and a paper template for the wall.'),
 *[pic(f'shelf/{n}',14+68.33*i,150,64,36) for i,n in enumerate(['olive','sage','rose','violet'])],name=N)
# TREE
opener('tree','Daily Tree','A coat stand made from nine straight pieces of wood. It leans on the wall, so it needs no drilling.',
 [('Course','BA Year 1'),('When','2026'),('Size','1250 mm tall, 300 mm wide'),('Made with','Solid timber, glue, nail gun. 1:5 models and Rhino')],still('tree',215,166,h=150,bg='tree'))
N='Daily Tree'
page(h(14,14,120,'A small model showed me the weak spot.'),tx(152,15,131,'The brief was to do more with less, so I kept to standard timber and straight cuts, with no difficult joinery. It can be made quickly. At 1:5 I fixed the hooks to the sides of the post and could see they would never hold a coat. The front and back faces give more wood to glue and nail into, so I moved them there. It still wants a second foot, to take more weight.'),
 pic('tree/studio',14,48,70,140,'The finished stand'),pic('tree/sketches',88,48,107,65.3,'First ideas'),pic('tree/model',199,48,26,65.3,'1:5 model'),pic('tree/models-2',229,48,54,65.3,'Building it at 1:5'),
 pic('tree/making-2',88,125,46,63,'Laid out before glue'),pic('tree/making-4',138,125,57,63,'Glued, then nailed'),pic('tree/hooks',199,125,84,63,'Seven hooks, both faces'),name=N)
# close
page(t('h1',14,14,250,'Have a bench free?').replace('<h1 ','<h1 data-d '),tx(14,48,120,'I’d love to hear about your studio.',''+MAIL+'',''+LINK+'',cls='lead'),
 pic('leftovers/holds-cut',14,118,269,64,bg=C['left'],fit=True),tx(170,49,113,linked('<b>On the bench now: London Leftovers</b><br>Old climbing holds from The Castle Climbing Centre, a bike from The Bike Project and hangers from Raeburn. Each keeps its marks and its colour, and gets new parts cut from hardwood offcuts.')),bg='left',name=NAME)

# ---------------- the look
css='''@font-face{font-family:A;src:url(../../assets/fonts/archivo.woff2);font-weight:100 900;font-stretch:62% 125%}
@page{size:297mm 210mm;margin:0}*{box-sizing:border-box;margin:0;padding:0}body{font:400 10.4pt/1.42 A;-webkit-print-color-adjust:exact;width:297mm}
section{position:relative;width:297mm;height:210mm;overflow:hidden;break-after:page}section:last-child{break-after:auto}
.a,figure{position:absolute}.a{z-index:2}.z0{z-index:0}.st{z-index:0}figure img{display:block;width:100%;object-fit:cover}figcaption{font-size:8.2pt;line-height:1.3;margin-top:1.6mm}
h1{font-weight:640;font-stretch:108%;letter-spacing:-.032em;line-height:.95;font-size:74pt}h2{font-weight:630;font-stretch:106%;letter-spacing:-.022em;line-height:1.04;font-size:27pt;text-wrap:balance}
.lead p{font-size:15pt;line-height:1.3}.s p{font-size:8.8pt;line-height:1.38}p+p{margin-top:2.2mm}b{font-weight:640}
.q p{font-size:21pt;line-height:1.14;font-weight:600;letter-spacing:-.018em}.q p+p{font-size:9.6pt;line-height:1.4;font-weight:400;letter-spacing:0;margin-top:4mm}
.fr{background:#eceeee;padding:4mm}.fr svg{display:block;width:100%}.pk{outline:.7mm solid #f3a712;outline-offset:-.7mm}.pick img{outline:.7mm solid #2350b8}
.folio{position:absolute;left:14mm;right:14mm;bottom:7mm;display:flex;justify-content:space-between;font-size:8pt}
h1[data-c]{font-size:47pt;line-height:1;text-wrap:balance}h1[data-d]{font-size:62pt}
a{color:inherit;text-underline-offset:.15em}.code{display:flex;gap:5mm}.code b{display:block;font-size:17pt;letter-spacing:-.02em}.big b{font-size:10.4pt}
'''
open('build/pdf/index.html','w').write(f'<!doctype html><html lang="en-GB"><meta charset="utf-8"><title>{NAME}, portfolio 2026</title><style>{css}</style><body>{"".join(P)}</body></html>')
print(len(P),'pages')
