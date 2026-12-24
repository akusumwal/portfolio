# Writes index.html and every page in work/. Run:  python3 build/pages.py
from lib import *
from settings import *

# ---------------- SAAR
# three small diagrams of the objects SAAR borrows from
def dia(cap,p,cls=''): return f'<figure{cls and f" class={cls}"}><div class="frame"><svg viewBox="0 0 320 240" fill="none" stroke="#17191b" stroke-width="5" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{p}</svg></div><figcaption>{cap}</figcaption></figure>'
O='#c97a00'
V='<path d="M40 178l60 32 60-32 60 32 60-32"/>' # the drawer floor, seen from the end
IDEAS='    <div class="row line" style="--c:4;--r:4/3">'+dia('Chopping board',V+'<path d="M36 122L92 70h192l-50 52zM36 122v18h198l50-52V70M234 122v18"/><g stroke="'+O+'"><path d="M86 140l14 44 14-44M206 140l14 44 14-44"/><ellipse cx="222" cy="88" rx="22" ry="8"/></g>')+dia('Weighing tray',V+'<rect x="40" y="118" width="240" height="38" rx="5"/><g stroke="'+O+'"><rect x="128" y="127" width="64" height="20" rx="4"/></g>'+''.join(f'<path d="M{x} 68h64q0 38-32 38t-32-38z"/>' for x in (50,128,206)))+dia('Utensil cradle',V+'<path stroke-width="11" d="M44 138L142 78M112 138L210 78M180 138L278 78"/><g stroke="'+O+'"><path d="M50 118l22 62 24-88M118 118l24 62 22-88M186 118l26 62 20-88"/></g>')+dia('Spice tray, the one I chose',V+''.join(f'<path d="M{x-46} 116h92v40l-46 40-46-40z"/><path d="M{x-50} 100h100v16h-100z"/>' for x in (100,220))+'<g stroke="'+O+'"><path d="M160 176V52q0-12-12-12h-8M160 52q0-12 12-12h8"/></g>','pick')+'</div>\n'
SOURCES='    <div class="row line one" style="--c:3;--r:4/3">'+dia('Chai carrier: a ring for each glass','<path d="M60 176h200M60 176v-62M160 176v-62M260 176v-62M110 200h200M60 176l50 24M260 176l50 24M85 188V52q0-14 14-14h172q14 0 14 14v136"/><g stroke="'+O+'">'+''.join(f'<ellipse cx="{x}" cy="{y}" rx="30" ry="12"/>' for x,y in [(82,112),(160,112),(238,112),(112,140),(190,140),(268,140)])+'</g>')+dia('Tiffin: a handle that folds','<rect x="100" y="86" width="120" height="38" rx="6"/><rect x="100" y="128" width="120" height="38" rx="6"/><rect x="100" y="170" width="120" height="38" rx="6"/><path d="M90 200V78M230 200V78"/><g stroke="'+O+'"><path d="M90 78V48q0-16 16-16h108q16 0 16 16v30"/><path d="M252 44q30 12 32 44M274 78l10 11 10-12" /></g>')+dia('Dabbawala: a code on the lid','<circle cx="160" cy="120" r="92"/><circle cx="160" cy="120" r="78"/><g stroke="'+O+'" stroke-width="9"><path d="M122 92v56M122 92h18q14 0 14 14t-14 14h-18M140 120q16 0 16 14t-16 14h-18M202 92h-24v24h12q16 0 16 16t-16 16h-14"/></g>')+'</div>\n'
b='    <div class="figs first">\n'+fig('saar/exhibit-close','Grey spice pots in a bent wire tray on an oak board. One pot is open and full of red chilli powder.','The working prototype: hand-bent aluminium, 3D-printed pots, real spices.','bleed stand')+'    </div>\n'
b+=beat('The drawer has two valleys in it.',
 ['bulthaup asked for something for the kitchen of the next 10 to 20 years. I started with their b3 drawer, which has a floor shaped like two Vs, each 95 mm wide and 20 mm deep. What should live in it?',
  'I looked in the showroom and in working kitchens. In the showroom the drawers were beautifully organised, but the spices were still loose glass jars, and nothing was made to be carried to the hob. In the kitchens everything stood in a fixed row, and a colour or a label told you what it was.'],
 figs(fig('saar/visit-drawer','An oak drawer with rows of small glass spice jars lying at an angle.','Showroom drawer','w3 h'),
      fig('saar/visit-jars','Steel-topped glass grinders in a metal rack, filled with salts and seeds.','Showroom rack','w3 h low'),
      fig('saar/visit-kitchen','A restaurant prep counter with steel tubs of chopped vegetables and herbs.','Restaurant prep counter','w3 h'),
      fig('saar/visit-knives','Knives with red, green and yellow handles on a magnetic strip under a colour chart.','Colour codes on the wall','w3 h low')))
b+=beat('Four ideas for the drawer. The spice tray was the one to carry on.',
 ['All four use the double V to hold themselves in place. The weighing tray needed a plug inside a drawer. The board and the cradle worked, but had no story to tell. The spice tray does something the drawer cannot: you lift it once and every spice comes with you.'],
 IDEAS)
b+=beat('The first version worked in the drawer, but it felt like any organiser.',
 ['I began with bulthaup’s own materials: a folded steel tray, 189 by 285 mm, with six square oak boxes that fill the grooves. It fitted. But nothing about it said who designed it, or why.'],
 figs(fig('saar/box-concept','Render of a folded steel tray holding six oak boxes with steel labels.','Render of the first version: folded steel and oak','w5'),
      fig('saar/box-drawing','Dimensioned drawing of the folded tray from the front, top and side.','189 × 285 mm, with two keels for the drawer grooves','w7',frame=True)))
b+=beat('So I looked at how India already carries things.',
 ['The chai carrier holds each glass in a ring of wire. The Mumbai tiffin has a handle that folds out of the way. The dabbawalas who deliver those tiffins read a short code painted on each lid.',
  'Rings, a folding handle, coded lids. That became SAAR, which means “essence” in Hindi.'],
 SOURCES)
b+=pull('Great design but unfortunately it is unmanufacturable on CNC wire bending machines. It has to be made from smaller parts and fabricated.',
 'A wire-bending manufacturer, replying to my first drawing. So I split it into parts. They quoted £375 for one frame, and I built the prototype myself.')
b+=scene('saar','One impossible wire became four simple shapes.',[
 ('Spine','× 1','264 mm of 3 mm rod. It runs down the middle and carries the handle.'),
 ('Rings','× 6','82 mm inside. Each one holds a pot by its rim.'),
 ('Cradles','× 3','179 mm wide, bent to the drawer’s double V so the tray cannot slide.'),
 ('Handle','× 1','Hooks over the spine. The only part that is not joined, so it folds either way.'),
 ('And then the pots','× 6','79 mm across, about 150 ml each. Rounded inside so spice does not collect in the corners.'),
 ('Lids','× 6','Push-on, with a code on top and a tag underneath.')],'saar/exhibit-cut')
b+=beat('Most of the CAD was taking parts away.',
 ['I drew five versions in one day. The outer rectangle looked odd, so it went. The rods underneath had no job once the cradles held the pots, so they went too.'],
 row(fig('saar/v2','CAD view of a wire frame with a rectangle around six rings.','Version 2, with a rectangle round it',frame=True),
     fig('saar/v3','CAD view of the frame with two long rods underneath and no rectangle.','Version 3, with rods underneath',frame=True),
     fig('saar/v4','CAD view of the frame with only rings, cradles, spine and handle.','Version 4, with neither','pick',frame=True),ratio='4/3',line=True,one=True))
b+=beat('Bent by hand, on plywood rigs I cut for it.',
 ['I started with a flask and a length of wire to find the ring size. Hand bends drift, so I cut two rigs. One is the drawer’s profile and the other is a disc for the rings, so every cradle and every ring comes out the same.',
  'The rod is 3 mm aluminium. Small collars close the rings, like the bands on a tiffin, a 3D-printed sleeve joins them to the spine, and oak blocks stop the handle. The pots are 3D printed too.'],
 row(fig('saar/wire-test-3','A length of wire bent into a ring around a black flask.','Finding the ring size'),
     fig('saar/wire-test-2','Fingers holding a small loop at the end of a wire.','First loop for the hinge'),
     fig('saar/pla-clips','Two wire rings closed with small collars.','Collars close the rings'),
     fig('saar/rings','Three pairs of wire rings laid out on a table.','Six rings, joined in pairs'),ratio='3/4')
 +figs(fig('saar/frame','A hand lifting the folding handle of the finished wire frame, on blue paper.','The whole frame, with a handle that folds','w8'),
      fig('saar/rig-template','Drawing of the bending template with the double V profile and its dimensions.','Template for the cradle rig','w4 low',frame=True),
      fig('saar/first-fit','Six grey pots sitting in the wire frame, codes on their lids.','First time all six pots went in','w8 s4')))
b+='''  <section class="beat">
    <div class="say">
      <h2>It fits with the drawer shut.</h2>
      <div class="txt"><p>The frame is 52 mm tall and 62 mm with the handle folded. The drawer allows 70. These are renders: drag across to see steel and walnut.</p></div>
    </div>
    <div class="figs"><div class="bleed"><div class="swap" style="margin-top:0">
      '''+img('saar/drawer-steel','Render of two spice trays in an open drawer with a steel insert.','100vw')+'''
      '''+img('saar/drawer-walnut','The same drawer with a walnut insert.','100vw',cls='over')+'''
      <input type="range" min="0" max="100" value="50" aria-label="Compare the steel drawer with the walnut drawer"><div class="rule"></div>
    </div><div class="swapcap"><span>Steel insert</span><span>Walnut insert</span></div></div></div>
  </section>

'''
b+=beat('Every lid has a code, and a tag you can tap.',
 ['My first codes named the spice, H-1 for haldi, which only made sense for Indian cooking. Now the letter is the job the spice does in the pan, so the lids work for any cuisine. An NFC tag inside the lid opens a refill page on your phone, with sets for six cuisines.',
  '<p><a class="go" href="https://akusumwal.github.io/saar/">Open the refill app '+ARROW+'</a></p>'],
 '''    <div class="codes">'''+''.join(f'<p><b>{c}</b>{n}</p>' for c,n in [('S-1','Seeds'),('G-2','Ground'),('C-3','Colour'),('H-4','Heat'),('A-5','Aromatic'),('B-6','Blend')])+'''</div>
    <ul class="phones" tabindex="0" aria-label="Screens from the refill app">'''+''.join('<li>'+img(f'saar/app-{i}',a,'(max-width: 48rem) 62vw, 33vw')+'</li>' for i,a in [(2,'App screen listing the Indian spice set.'),(3,'App screen showing the set in my drawer and how full each pot is.'),(4,'App screen with past refills.')])+'''</ul>
''')
b+=beat('The film.',['58 seconds, modelled and animated in Blender from the same CAD file.'],
 '''    <div class="figs"><figure class="bleed"><video controls preload="none" playsinline poster="../assets/img/saar/film.webp" width="1280" height="720" aria-label="One minute film showing how SAAR works"><source src="../assets/video/saar-film.mp4" type="video/mp4"></video></figure></div>
''')
b+=beat('It won the bulthaup Mayfair Award.',
 ['On 2 December 2026 the prototype was shown at The Future Kitchen in the bulthaup Mayfair showroom, and picked as the winner. A senior designer from bulthaup Mayfair presented the award. It was also shown in the Atrium at London Met.'],
 figs(fig('saar/exhibit','The SAAR prototype on an oak board at the bulthaup showroom, with its label and a picture card.','On the island in the showroom, with its label','w7'),
      fig('saar/exhibit-island','A white kitchen island in the bulthaup Mayfair showroom, with student projects laid out along it.','The showroom on the day','w5 low')))
b+=beat('Next, in welded steel.',
 ['I would have the frame welded in stainless steel by a wire specialist, make the pots in steel with airtight lids, and put wood inside the lids so the tag can still be read through them.'],
 figs(fig('saar/hero','Render of the steel spice tray on a dark worktop with its handle up.','Render: how it should look in steel','bleed')))
page('saar','SAAR, a spice tray','SAAR','A spice tray that sits in the drawer, then lifts out and comes with you to the hob.',
 'SAAR is a wire spice tray for the bulthaup prism drawer. Winner of the bulthaup Mayfair Award 2026.',
 [('Course','BA Year 2, Future Kitchen brief'),('When','September to December 2026'),('Result','Winner, bulthaup Mayfair Award'),('Made with','Rhino, Blender, hand-bent aluminium, 3D printing')],
 b,'saar/exhibit-cut','The SAAR prototype: grey pots in a wire tray.',' data-size=".94" data-small=".97"')

# ---------------- TABLE
b=beat('Down for coffee, up for dinner.',
 ['The client is a chef who wanted one table to do several jobs in a small room. Shut, it is a coffee table 450 mm high. Lift the top and it rises to 600 mm and comes towards you, so you can eat or work on the sofa without bending over.'],
 figs(fig('table/raised','The coffee table with its top raised on black metal arms, in front of blue and grey armchairs.','','bleed stand'),
      fig('table/laptop','A laptop on the raised table top.','High enough to work at','w5'),
      fig('table/front','The coffee table closed, showing the red, black and blue inlay on its front.','Closed, you cannot see the mechanism','w7 low')))
b+=beat('Each sketch went back to the client.',
 ['The first ideas were too big. The client called one top huge, heavy and unnecessary, and they were right. Each round lost some bulk and kept what they liked.'],
 figs(fig('table/sketch-5','Sketchbook page with four variations of the table and handwritten notes.','Too much going on','w4 s3',frame=True),
      fig('table/sketch-1','Sketchbook page with early table shapes and notes.','Sliding tops, folding ends','w4 low',frame=True),
      fig('table/sketch-2','Sketchbook page that merges ideas after talking to the client.','What the client liked, put together','w6',frame=True),
      fig('table/sketch-4','Pencil drawing titled Final Design, showing the table with its inlay.','The one we chose','w6 low pick',frame=True)))
b+=pull('As much as I like the storage it is not a need.','The client, once the table had legs. So the pull-out extension and the middle shelves went, and two drawers stayed.')
b+=beat('The red circle is let into the wood.',
 ['My client loves Bauhaus and Art Deco, so the side of a plain box got a circle, a square and some lines. The shapes are laser-cut from acrylic that other students had already used. A CNC router cut 3 mm pockets for them, so the plastic sits level with the timber.'],
 figs(fig('table/cnc','The front panel on a workbench with a circle, bars and a square routed into it.','3 mm pockets, so the acrylic sits level','w5'),
      fig('table/inlay','Red circle, black bars and a blue square fitted into the wooden panel.','Checking the fit','w7 low'),
      fig('table/corner','Corner of the finished table: brass rod handle at one end and the inlay on the front.','The brass handle at the end, the inlay on the front','w7'),
      fig('table/acrylic','Sheets of yellow, red and blue acrylic in a storage rack.','Where the acrylic came from','w5 low')))
b+=scene('table','How it goes together.',[
 ('Body','','Glued and clamped, with the runners and the lift arms fitted while there was still room to drill.'),
 ('Inlay','× 5','3 mm acrylic, taped into 3 mm pockets.'),
 ('Legs','× 4','Hairpin legs, screwed on at equal distances from the edge.'),
 ('Drawers','× 2','One at each end, on metal runners.'),
 ('Lift arms','× 2','Bought in, not made by me. They bring the top up and towards you.'),
 ('Top','× 1','Birch, in a sapele frame.')],'table/cut',' data-size=".76" data-small=".82"')
b+=beat('The sapele kept bending, so the birch holds it straight.',
 ['The top is a sapele frame around a birch panel. The frame warped as I made it. I clamped it straight, fitted the birch inside and screwed the two together, and each now keeps the other in line.'],
 figs(fig('table/carcass','The table body standing on its end, fitted together dry.','Dry fit, no glue yet','w4'),
      fig('table/frame','A dark hardwood frame held square with a strap clamp.','The sapele frame, clamped straight','w4 low'),
      fig('table/sanding','Fingers sanding the edge of a drawer with yellow sandpaper.','Drawer edges, 80 grit first','w4')))
b+=beat('It had to hold 30&nbsp;kg. The lift held&nbsp;50.',
 ['That was the target in my specification. I tested the raised top with weights and with the things people put on tables every day, and the lift mechanism carried up to 50&nbsp;kg. The lift arms, legs and drawer runners are bought in. I made the rest around them.', 'The arms did not fit at first, because I had missed a dimension. I routed a groove down each side and set in strips stained walnut, so the fix looks like part of the design.'],
 figs(fig('table/lift','Side view of the raised top with its black arms and gas strut.','Arms and gas strut','w8'),
      fig('table/load','A heavy dumbbell resting on the end of the table top.','Testing with a dumbbell','w4 low')))
b+=beat('Storage where you would reach for it.',
 ['There is space under the lifting top, and a drawer at each end. The handles are brass rod, polished on a lathe and held by brackets I 3D printed. In testing the brackets turned out to be too weak, so I set them in epoxy.'],
 figs(fig('table/drawer','An open drawer with two design books inside and a brass handle.','A drawer at each end','w7'),
      fig('table/storage','Looking down into the storage space, with books and paper inside.','And space under the top','w5 low'),
      fig('table/sketch-3','Sketches of angled drawer handle brackets.','Bracket ideas','w4',frame=True),
      fig('table/end','End view of the table with its drawer and brass handle.','The bracket I printed','w8')))
b+=beat('Next time the drawers will close flush.',
 ['These sit 2 to 3 mm proud. I would also make new handle brackets, strong enough to carry the brass without glue, and hang a net under the curved cut-out, to use the empty space there for books.',
  'It was shown at the End of Year 13 Exhibition at Dover Grammar School for Boys in 2024. The 3D model at the top of this page is rebuilt from my drawings and photos.'])
page('table','Lift-top coffee table','Coffee table','A coffee table whose top lifts up, for eating or working on the sofa.',
 'A coffee table with a lifting top, Bauhaus inlay and two drawers. I designed and made it, with CNC and laser-cut parts.',
 [('Course','A-Level Design and Technology'),('When','2023 to 2024'),('Size','850 × 450 mm body, 900 × 500 mm top. 450 mm high, 600 mm with the top up'),('Made with','Timber body, sapele and birch top, acrylic, hairpin legs. Fusion 360, CNC, laser cutting')],
 b,'table/cut-raised','The coffee table with its top raised.',' data-size=".84" data-small=".97"')

# ---------------- CUP
b=beat('The fifth handle was the right one.',
 ['The cup had to be slip-cast in a small batch, at most 90 mm tall and 80 mm wide, and any handle had to be solid, not a loop for a finger. I wanted to make it only from Bauhaus shapes. I tried bowls, then kept a plain cylinder. For the handle I drew five versions in Rhino. A bar and a cone, a ball on a tall cone, a bar and a ball. The one I chose is a ball sitting on a small cone, which gives your fingers something to grip.'],
 view('iterations','The five handles, from my CAD file.',size='1.62',small='1.1',still='cup/iterations',field='lamp'))
b+=beat('It starts as something you can sand.',
 ['I 3D printed the cup as a master and sanded the layer lines away, because plaster copies everything, scratches included.'],
 figs(fig('cup/master','White 3D-printed cup with a ball and cone handle, beside a piece of sandpaper.','The master','w7'),
      fig('cup/card-model','A skeleton cup made from thin curved ribs.','An early laser-cut model, to judge the size of an espresso cup in the hand','w5 low')))
b+=scene('mould','How the mould works.',[
 ('Master','','3D printed, sanded, then sprayed so the plaster lets go of it.'),
 ('First half','','The master lies half in clay. Plaster covers the half that shows.'),
 ('Second half','','Turn it over, take out the clay, pour again.'),
 ('Base','','The cup has a recess underneath, so the mould needs a third part.'),
 ('Slip','','Liquid clay sits in the mould for about five minutes, then gets poured out. Three times, to build up the wall.'),
 ('Cup','','Open the mould. When it works, the cup comes out in one piece, handle and all.')],'cup/cut-greenware',' data-size=".92" data-small="1.02"')
b+=beat('Plaster only gives you a few minutes.',
 ['I add it to the water a little at a time, until small islands sit on the surface. Then stir out the bubbles, pour, and tap the box so the last ones rise.'],
 figs(fig('cup/plaster-setup','The cup master half buried in clay with a plaster board standing next to it.','Bedded in clay','w6'),
      fig('cup/mould-half','Half of the master sitting in a block of set plaster.','First half set','w6 low'),
      fig('cup/plaster-pour','Plaster powder being poured into a bowl of water.','Mixing','w4'),
      fig('cup/strapped','A closed plaster mould tied with black straps.','Strapped shut for pouring','w8')))
b+=beat('I had to make the mould twice.',
 ['Cups from the first mould came out with a weak handle. The second is cleaner, and round keys lock its three parts so nothing moves while the clay sets. With both moulds running I could cast about four cups a day.'],
 row(fig('cup/mould-first','A rough three-part plaster mould with chipped edges.','First mould'),
      fig('cup/moulds','A clean three-part plaster mould with round keys.','Second mould, with keys','pick'),ratio='4/3',one=True)
 +figs(fig('cup/in-mould','A freshly cast cup sitting in its open mould.','A fresh cast, before the seam is cleaned off','w8 s4')))
b+=beat('The handles kept falling off.',
 ['The ball and cone were too heavy for the thin wall. I made them hollow, closed them by hand with a little slip, and added pin holes so air and moisture could get out in the kiln.'],
 figs(fig('cup/casts','Two rough cast cups, one with its handle broken off.','Solid handles, too heavy','w8 s4')))
b+=beat('Sponge, spray, fire.',
 ['Seams are wiped down with a damp sponge. Then the glaze is sprayed while the cup turns, so it goes on evenly.'],
 row(fig('cup/sponging','A yellow sponge on a tool smoothing the rim of a cup.','Taking off the seam'),
     fig('cup/wheel','An unglazed cup on a potter’s turntable.','Ready to glaze'),
     fig('cup/spray','A spray gun aimed at the cup on its turntable.','Spraying'),ratio='4/5'))
b+=beat('The test cups came out glossy, but not whole.',
 ['One lost its cone and one lost its whole handle. The glaze worked, which is what they were testing.'],
 figs(fig('cup/glazed','A glossy white cup with a ball on its side and no cone.','Lost its cone','w5'),
      fig('cup/pair','Two glazed white cups on a glass table, with a steel rule in front.','And its neighbour, with no handle at all','w7 low')))
b+=beat('The next cup gets a lighter handle.',
 ['Both broke at the handle, one below the ball and one where the ball meets the cup. I would hollow out the ball and cone from the start, and leave more time for drying, because the mould, the cast and the glaze each took longer than I expected. Then colour: red, yellow, blue and black glazes. You can try some of those at the top of this page.'],
 figs(fig('cup/greenware','A dry cast cup with its ball and cone handle in one piece.','A whole cast, handle and all, before firing','w8 s4'),
      fig('cup/render','Render of four cups on pink: all white, white with a red ball, black with a yellow ball, and all blue.','Render: glazes I want to try','bleed')))
page('cup','Espresso cup','Espresso cup','A cylinder, a ball and a cone, slip-cast in plaster moulds.',
 'A Bauhaus-inspired espresso cup with a ball and cone handle, slip-cast in a three-part plaster mould.',
 [('Course','BA Year 1'),('When','2026'),('Made with','Rhino, 3D-printed master, three-part plaster mould, slip casting, sprayed white glaze')],
 b,'cup/cut-greenware','The espresso cup with its ball and cone handle.',' data-size=".74" data-small=".94"')

# ---------------- LAMP
b=beat('Nine discs stand between you and the bulb.',
 ['The brief wanted soft light that washes over a wall, using sheet metal or tube. So from the front the discs hide the bulb. Their backs are bare metal, so the light bounces off them and comes out round the edges.',
  'I designed it in card first. Card is quick, so I could move a disc, stand back, and move it again until the gaps and overlaps were right. The colours stayed, but on the finished lamp blue went from the bottom to the top.'],
 figs(fig('lamp/card-front','Card model of the lamp: yellow, dark green and pale blue circles on a thin frame.','Card model, front','w5'),
      fig('lamp/card-angle','The card model seen from an angle, showing the discs on each side.','And from the side','w5 s8 low'),
      fig('lamp/mockups','Discs of white, pink, grey and green materials laid on a dark blue folder.','Trying materials next to each other','w8')))
b+=beat('The frame is drawn with rod.',
 ['Three square loops, joined by uprights. The first ones were copper-coloured rod. The finished lamp uses steel.'],
 figs(fig('lamp/rods-bent','Three square loops of copper-coloured rod on a wooden bench.','Three loops','w5'),
      fig('lamp/rods','A tall open frame made from bent copper-coloured rod.','First test frame','w5 low')))
b+=beat('From flat sheet to nine discs.',
 ['Each disc is cut on the hand shears and rounded on the belt sander. The outside is painted. The inside stays bare, so the metal throws the light back.'],
 figs(fig('lamp/shears','A piece of sheet metal in the jaws of blue bench shears.','Square corners off first, on the shears','w5'),
      fig('lamp/sander','A metal disc being rounded on a belt sander.','Then round, on the metal belt sander','w7 low')))
b+=beat('A black clip the size of a coin does all the joining.',
 ['No screws show from the front. I 3D printed a round clip that grips two rods where they cross, and the disc sits on its face. One shape, used all over the lamp.'],
 figs(fig('lamp/clips','Backs of the metal discs, each with a black round clip holding crossed steel rods.','Behind the discs: bare metal, bent rod and a clip at every crossing','bleed'),
      fig('lamp/clips-row','Nine black clips threaded on a rod like beads.','Nine clips, printed and threaded on a rod','w8'),
      fig('lamp/inside','Inside the lamp: a candle bulb, its black holder and the steel rods.','Holding the bulb too','w4 low')))
b+=scene('lamp','From a wire frame to a lamp.',[
 ('Frame','× 1','Three square loops of steel rod and the uprights that join them.'),
 ('Clips','× 10','3D printed. Each grips two rods where they cross.'),
 ('Bulb','× 1','A candle bulb, held in the middle by the same kind of clip.'),
 ('Discs','× 9','Three on each side, leaving the back open to the wall.')],'lamp/cut')
b+=beat('Painted by hand, brush marks and all.',
 ['Blue, green and yellow. From the front you only see colour. From above you see how it is held together.'],
 figs(fig('lamp/final','The finished lamp in the workshop: blue, green and yellow metal discs.','In the workshop','w4'),
      fig('lamp/above','Looking down into the lamp at the bulb and the steel frame.','From above','w8 low')))
b+=beat('It still needs a way onto the wall.',
 ['The back is left open for it, but the fixing is the part I have not solved. Here it stands on a surface. I would also paint the discs more smoothly.'],
 figs(fig('lamp/render','Render of the lamp on a dim wall. Light escapes between the discs and fans out across the plaster.','Render from my CAD file: how the light would fall on a wall','bleed stand')))
page('lamp','Wall sconce','Wall sconce','Nine painted discs around one bulb, for soft light at home.',
 'A wall light made from nine painted metal discs on a bent steel frame, held by 3D-printed clips.',
 [('Course','BA Year 1'),('When','2026'),('Stage','Working prototype, wall fixing still to solve'),('Made with','Sheet metal, steel rod, 3D-printed clips, paint. Card models and Rhino')],
 b,'lamp/cut','The finished lamp with blue, green and yellow discs.',' data-size=".76" data-small=".94"')

# ---------------- SHELF
b=beat('Small enough to carry home under your arm.',
 ['That is the idea behind the Boxed Collection by SCP, the London design shop: pieces a customer can buy, box and all, and take home the same day. The box is a standard DHL one, 480 × 400 × 390 mm, and SCP makes 10 to 50 at a time.',
  'So the shelf has to be wider than its own box, and easy to make again and again.'],
 figs(fig('shelf/made','The walnut shelf lying on a table, with the pale plywood loop model behind it.','The walnut shelf I made, with the first loop model behind it','bleed')))
b+=beat('It started as one strip, bent into a loop.',
 ['The two sides hold small things. Hats and scarves were meant to go in the curve. I drew it, then bent thin plywood round to see it for real.'],
 figs(fig('shelf/loop1','Render of a shelf made from one strip of wood with a full loop in the middle.','First idea, from my slides','w5'),
      fig('shelf/ply-loop','A strip of pale plywood bent into a loop, seen from the side.','The same loop in bent plywood','w7 low')))
b+=pull('Form over function.','The feedback on the loop, from my notes. The curve is open at the back, so a hat would fall straight out.')
b+=scene('shelf','One bent sheet makes the whole shelf.',[
 ('Layers','','Thin sheets with glue in between. Thin enough to bend.'),
 ('Bend','','Pressed round one curve and left to set, so the wood keeps the shape.'),
 ('Cut','× 2','One wide sheet cuts into two matching pieces, with slots halfway through.'),
 ('Slot','','Turn one round and push the slots together. Each piece holds the other.'),
 ('Hang','','Three places to stand things, and a leg pointing down to hang things from.'),
 ('Pack','','Pull the two apart and they lie in the box, one round the other.')],'shelf/cut',' data-small=".84"')
b+=beat('Bent once, cut in two, packed in one box.',
 ['Laminated bending suits a company like SCP. The same mould is used every time, and one pressing gives both halves. In the box they sit round a packet with the screws and a paper template for the wall.'],
 figs(fig('shelf/sheet','Render of a bent walnut sheet with a cut line down the middle and two slots.','One sheet: a cut down the middle and two slots','w4'),
      fig('shelf/box','Render of an open box with the two bent pieces standing inside.','Both halves in the box','w8 low'),
      fig('shelf/box-plan','Render looking straight down into the box, with a white packet in the middle.','From above, with the screws and the template','w8')))
b+=beat('Then I tried it with tins.',
 ['I bent the real pieces from thin wood with a walnut face. I hung them on the kitchen drawer handles and put a full tin on each.'],
 figs(fig('shelf/tins','Two bent walnut pieces hanging from drawer handles, each holding a food tin.','Two pieces, two tins, two rubber bands','w6 s4')))
b+=beat('One shelf, four walls.',
 ['Walnut is dark and warm, so it can take a strong colour behind it. The model at the top has the same walls to try.'],
 row(*[fig(f'shelf/{n}',f'Render of the walnut shelf on {a} wall, with a plant and small things on it.') for n,a in [('olive','an olive green'),('sage','a pale sage'),('rose','a deep pink'),('violet','a violet')]],cols=2,ratio='1.926'))
page('shelf','Bent wood shelf','Bent wood shelf','Two bent pieces of walnut that slot together on the wall and come apart to fit in a box.',
 'A wall shelf in bent walnut, designed for the SCP Boxed Collection brief. Two pieces slot together and pack into one box.',
 [('Course','BA Year 1'),('When','Autumn 2025'),('Stage','Prototype in walnut-faced wood'),('Made with','Laminated bending, walnut, plywood models. Rhino renders')],
 b,'shelf/cut','The bent walnut shelf on an olive wall.',' data-size=".74" data-x=".215" data-small=".85"')

# ---------------- TREE
b=beat('The brief was to do more with less.',
 ['Simple Systems asks for small furniture that is easy to put together by hand, in the spirit of Ishinomaki Lab: solid wood, glue, nails, and as little material as possible. So I kept to standard timber and straight cuts, with no difficult joinery. It can be made quickly.',
  'I drew a coat stand that branches like a tree and leans on the wall, so it needs no drilling. That makes it right for a rented room or a small hallway.'],
 figs(fig('tree/studio','The finished coat stand leaning on a white wall, seen whole.','','w4'),
      fig('tree/sketches','Three line sketches of coat stands with branching hooks.','First ideas','w8 low',frame=True)))
b+=beat('A small model showed me the weak spot.',
 ['At 1:5 I fixed the hooks to the sides of the post, and could see they would never hold a coat. The front and back faces give more wood to glue and nail into, so I moved them there.'],
 figs(fig('tree/models-2','Thin strips of wood on a cutting mat, being assembled into a small model.','Building it at 1:5','w7'),
      fig('tree/model','A small pale model of the coat stand against a black background.','The model, with hooks on the sides','w4 low')))
b+=scene('tree','Nine pieces of wood.',[
 ('Post','× 1','20 × 32 × 1250 mm. High enough for a coat, light enough to carry.'),
 ('Base','× 1','8 × 70 × 300 mm. Stops the post slipping on the floor.'),
 ('Hooks','× 7','20 × 20 × 120 mm. Three level, four at 45 degrees, on both faces.')],'tree/cut')
b+=beat('Cut, sand, lay out, glue, nail.',
 ['The technician cut the timber to size and I sanded it. I tested the nails on scrap first: too short and the joint is weak, too long and they come out the other side.'],
 row(fig('tree/timber','Lengths of timber on a workbench.','Cut to size'),
     fig('tree/making-1','A square wooden hook resting on sandpaper.','Sanded'),
     fig('tree/making-2','The post and hooks laid out on a bench.','Laid out before any glue'),
     fig('tree/making-4','A nail gun fixing a hook to the post.','Glued, then nailed'))
 +figs(fig('tree/joint','Close view of a hook with two small nails in it.','Two nails hold it while the glue sets','w8 s4')))
b+=beat('Seven hooks, both faces.',
 ['The level ones are for caps, scarves and tote bags. The slanted ones are for jackets and coats.'],
 figs(fig('tree/hooks','Looking up the finished coat stand at its hooks.','From below, hooks front and back','w6'),
      fig('tree/front','The finished coat stand against a white wall.','Level and slanted, in turn','w6 low')))
b+=beat('It wants a second foot.',
 ['I would add a second board at the front of the foot so it can take more weight, fill the nail marks, and stain the hooks a different colour from the post. The model at the top has a few to try.'],
 figs(fig('tree/detail','The foot of the coat stand where the post meets the base board.','The base today','w8 s4')))
page('tree','Daily Tree, a coat stand','Daily Tree','A coat stand made from nine straight pieces of wood.',
 'Daily Tree is a leaning coat stand made from nine straight cuts of timber, glue and pins.',
 [('Course','BA Year 1'),('When','2026'),('Size','1250 mm tall, 300 mm wide'),('Made with','Solid timber, glue, nail gun. 1:5 models and Rhino')],
 b,'tree/cut','The Daily Tree coat stand.',' data-size=".84" data-small=".96"')

# ---------------- LEFTOVERS
hero='''<section class="open" data-field="left">
    <header>
      <h1>London Leftovers</h1>
      <p class="for">'''+SUB['left']+'<span>'+ASK['left']+'</span>'+'''</p>
      <p class="lead">Things London has finished with, and what they could do next. This one is still on the bench.</p>
    </header>
    <div class="holds">'''+img('leftovers/holds-cut','Six old climbing holds in a row: yellow, black, spotted purple, green, yellow and red.','100vw',True)+img('leftovers/holds-a','','100vw',cls='more')+img('leftovers/holds-b','','100vw',cls='more b')+'''</div>
  </section>'''
b=beat('Three places in London gave me things they had finished with.',
 [linked('The brief is to find a new life for things people have finished with, so I started by asking. The Castle Climbing Centre gave me retired holds of every size. The Bike Project gave me a whole bike. Raeburn, the fashion studio that remakes surplus fabric, gave me hangers, lanyards and cloth.')],
 figs(fig('leftovers/bag','A bright orange bag full of old climbing holds in many colours.',linked('Holds from The Castle Climbing Centre'),'w5'),
      fig('leftovers/bike','An old mountain bike on a stand in a bike workshop.',linked('A bike from The Bike Project'),'w7 low'),
      fig('leftovers/bike-parts','The same bike taken apart on the floor.','The same bike, taken apart','w7'),
      fig('leftovers/hangers','Black clothes hangers and printed lanyards on camouflage fabric.',linked('Hangers and lanyards from Raeburn'),'w5 low')))
b+=beat('The plan: new parts in hardwood.',
 ['The old object has to stay easy to see, so each one keeps its marks and its colour. I add parts cut from hardwood offcuts that give it a new job.',
  'This page will grow as the work does.'],
 figs(fig('leftovers/holds-wide','Six climbing holds lined up on a white bench below a bookshelf.','','bleed')))
page('left','London Leftovers','London Leftovers','','An ongoing reuse project with objects from The Bike Project, The Castle Climbing Centre and Raeburn.',
 [('Course','BA Year 2'),('When','November 2026, in progress'),('With',linked('The Bike Project, The Castle Climbing Centre, Raeburn'))],
 b,'leftovers/holds-cut','',hero=hero)

# ---------------- HOME
def piece(id,h,p,meta,right=False,attrs='',photo='',cap='',alt=''):
    return f'''  <section class="piece{' r' if right else ''}" data-field="{id}" data-obj="{id}"{attrs}>
    <div class="hold">
      <canvas class="stage" aria-hidden="true"></canvas>
      {poster(id,-.2 if right else .17,-.03,num(attrs,'size',.74),0,-.2,num(attrs,'small',.94),'',alt)}
      <figure class="real">{img(photo,'','(max-width: 48rem) 86vw, 50vw',root='')}<figcaption>{cap}</figcaption></figure>
      <div class="say">
        <h2>{h}</h2>
        <p class="for">{SUB[id]}<span>{ASK[id]}</span></p>
        <p>{p}</p>
        <p class="meta">{meta}</p>
        <a class="go" href="work/{FILE[id]}.html">See how it was made {ARROW}</a>
      </div>
    </div>
  </section>

'''
reel=[('cup/plaster-setup','The cup master half buried in clay.','Bedding the cup master in clay'),('table/cnc','Routed pockets in a wooden panel.','Pockets for the inlay'),('saar/frame','A hand lifting the handle of a wire frame.','The spice tray frame, handle up'),('lamp/clips','Backs of metal discs with black clips.','Clips that hold the lamp together'),('tree/making-4','A nail gun fixing a hook.','Pinning a hook'),('cup/strapped','A plaster mould tied with straps.','A mould, strapped for pouring'),('table/sanding','Fingers sanding a drawer edge.','Drawer edge, 80 grit'),('saar/rings','Pairs of wire rings.','Six rings before joining'),('lamp/shears','Sheet metal in bench shears.','Cutting discs'),('cup/sponging','A sponge smoothing the rim of a cup.','Taking off the seam'),('more/shelf-model','A strip of pale wood bent into a loop to make a small wall shelf.','Model for a bent shelf')]
# the tiles under the opening: colour, page, name, picture size
ALL=[('saar','saar','SAAR',557,373),('table','coffee-table','Coffee table',678,341),('cup','espresso-cup','Espresso cup',514,443),('lamp','wall-sconce','Wall sconce',449,596),('shelf','bent-wood-shelf','Bent wood shelf',700,348),('tree','daily-tree','Daily Tree',286,629),('left','london-leftovers','London Leftovers',425,352)]
START='lamp' # the object the home page opens on: saar, table, cup, lamp, shelf or tree. SAAR comes straight after, so a different one stops it showing twice.
home=head(f'{NAME}, product and furniture designer',f'I’m {NAME}, a second-year Product and Furniture Design student in London. I won the bulthaup Mayfair Award 2026.','')+early('','home',START)+f'''<script type="module" src="assets/js/home.js"></script>
</head>
<body>
{bar('',True,START)}
<main id="main">
  <section class="hero" data-field="{START}">
    <canvas class="stage" aria-hidden="true"></canvas>
    {poster(START,.24,-.06,{'table':.6,'saar':.68,'tree':.68,'cup':.58,'lamp':.72,'shelf':.66}[START],0,-.23,.94,'','',True)}
    <h1>I make objects that <span class="nb"><a href="work/saar.html" data-obj="saar">fold</a>,</span> <span class="nb"><a href="work/coffee-table.html" data-obj="table">lift</a>,</span> <span class="nb"><a href="work/espresso-cup.html" data-obj="cup">stack</a>,</span> <span class="nb"><a href="work/wall-sconce.html" data-obj="lamp">glow</a>,</span> <a href="work/bent-wood-shelf.html" data-obj="shelf">bend</a> and <span class="nb"><a href="work/daily-tree.html" data-obj="tree">lean</a>.</span></h1>
    <div class="foot">
      <p>I’m {NAME}, a second-year Product and Furniture Design student in London, looking for studio experience. I won the bulthaup Mayfair Award 2026.</p>
      <button class="play" type="button"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="3" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M7 5v14M17 5v14"/></svg><span>Pause</span></button>
    </div>
  </section>

  <nav class="all" id="work" aria-label="All projects">
'''+''.join(f'''    <a href="work/{f}.html" data-field="{k}"><img src="assets/img/all/{k}.webp" width="{w}" height="{h}" alt=""><span>{n}<small>{SUB[k]}</small></span></a>
''' for k,f,n,w,h in ALL)+'''  </nav>
'''
home+=piece('saar','SAAR','Six spices in one wire tray. It sits in the drawer and lifts out to the hob.','Winner, bulthaup Mayfair Award 2026',photo='saar/exhibit-close',cap='The prototype, on show at bulthaup Mayfair',alt='The SAAR spice tray prototype.',attrs=' data-size=".9" data-small=".97"')
home+=piece('table','Coffee table','The top lifts up and comes towards you, for dinner on the sofa.','Birch and sapele, 2024',True,photo='table/raised',cap='The finished table, top raised',alt='The coffee table with its top raised.',attrs=' data-size=".86" data-small=".9"')
home+=piece('cup','Espresso cup','A cylinder, a ball and a cone, cast in plaster moulds I made myself.','Slip-cast ceramic, 2026',photo='cup/greenware',cap='A whole cast, before firing',alt='The espresso cup.',attrs=' data-size=".8" data-small=".94"')
home+=piece('lamp','Wall sconce','Nine painted metal discs around one bulb.','Sheet metal and steel rod, 2026',True,photo='lamp/final',cap='The finished lamp',alt='The wall sconce.',attrs=' data-size=".8" data-small="1"')
home+=piece('shelf','Bent wood shelf','Two bent pieces of walnut slot together on the wall. Pull them apart and they fit in a box.','Walnut-faced wood, 2025',photo='shelf/made',cap='The shelf I made, on a table',alt='The bent wood shelf.',attrs=' data-size=".82" data-small=".96"')
home+=piece('tree','Daily Tree','A coat stand that leans on the wall. Nine straight pieces of wood, no drilling.','Timber, 2026',True,photo='tree/studio',cap='The finished stand',alt='The Daily Tree coat stand.',attrs=' data-size=".88" data-small=".96"')
home+=f'''  <section class="bench" data-field="left">
    <div class="in">
      <h2>London Leftovers<small>{SUB['left']}<span>{ASK['left']}</span></small></h2>
      <div class="txt"><p>On the bench now. Old climbing holds, a whole bike and some heavy clothes hangers, each waiting for a new part in hardwood.</p><a class="go" href="work/london-leftovers.html">See where it is up to {ARROW}</a></div>
    </div>
    {img('leftovers/holds-cut','Six old climbing holds in a row, in bright colours.','(max-width: 48rem) 165vw, 100vw',root='')}
    <div class="shelf"></div>
  </section>

  <section class="strip" aria-labelledby="making">
    <div class="top"><h2 id="making">Most of my time goes into the bits you never see.</h2><p>Moulds, rigs, clips, test pieces and a fair amount of sanding.</p></div>
    <ul class="reel" tabindex="0" aria-label="Photos from the workshop. Scroll sideways.">
'''+''.join(f'      <li>{img(p,a,"60vh",root="")}<p>{c}</p></li>\n' for p,a,c in reel)+f'''    </ul>
  </section>

  <section class="about" id="about">
    <div class="grid">
      <h2>I think with my hands first, then the computer.</h2>
      <div class="big">
        <p>I’m a second-year Product and Furniture Design student at London Metropolitan University. I go from sketch to CAD to something you can pick up, as fast as I can, because the object always tells me what I got wrong.</p>
        <p>I have also spent more than three years working front of house in hotels and hospitality. It taught me to listen to people, explain things clearly and stay calm when it gets busy.</p>
        <p>I’m looking for experience in a furniture, product or interiors studio.</p>
      </div>
      <figure>{img('more/year1','A table covered with a year of projects: the lamp, coat stand, cups, moulds, bent wood shelf and sketchbooks.',root='')}<figcaption>First-year work, on one table.</figcaption></figure>
      <div class="lists">
        <div><h3>Shown</h3><ul><li>bulthaup Mayfair showroom, 2026. Winner, bulthaup Mayfair Award</li><li>London Met Atrium, 2026</li><li>End of Year 13 Exhibition, Dover, 2024</li></ul></div>
        <div><h3>Making</h3><ul><li>Timber and plywood</li><li>Mould making and slip casting</li><li>Sheet metal and rod</li><li>CNC routing, laser cutting, 3D printing</li><li>Machine sewing</li></ul></div>
        <div><h3>Computer</h3><ul><li>Rhino, Fusion 360, Blender</li><li>Photoshop, Illustrator, Premiere Pro</li><li>HTML, CSS, JavaScript</li></ul></div>
        <div><h3>Studying and helping</h3><ul><li>BA (Hons) Product and Furniture Design, London Met, 2025 to now</li><li>Course Representative</li><li>Student Council Member</li><li>Adobe Student Ambassador</li></ul></div>
      </div>
    </div>
  </section>
</main>

<footer class="end" id="contact" data-field="saar">
  <h2>Have a bench free? I’d love to hear about your studio.</h2>
  <div class="ways"><a href="mailto:{EMAIL}">{EMAIL}</a><a href="{LINKEDIN}">LinkedIn</a></div>
  <small>{NAME}, London, 2026</small>
</footer>
</body>
</html>
'''
open(R+'index.html','w').write(home)

# ---------------- 404 (GitHub Pages shows this for any address that does not exist)
lost=head(f'Page not found, {NAME}','This page does not exist.','/','404.html')
open(R+'404.html','w').write(lost.replace('"/assets/','"assets/').replace('<link rel="icon"','<script>document.write("<base href=\'"+(location.hostname.endsWith("github.io")?"/"+location.pathname.split("/")[1]+"/":"/")+"\'>")</script>\n<link rel="icon"')+f'''</head>
<body data-field="cup">
<main id="main" class="lost" data-field="cup">
  {img('cup/casts','Two rough cast cups, one with its handle broken off.',root='',eager=True)}
  <div><h1>This one broke.</h1><p>The page you asked for is not here. It happens to cups too.</p><a class="go" href="index.html">Back to the work {ARROW}</a></div>
</main>
</body>
</html>
''')
