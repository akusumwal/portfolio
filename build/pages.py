# Writes index.html and every page in work/. Run:  python3 build/pages.py
from lib import *
from settings import *

# ---------------- SAAR
b=beat('It won the bulthaup Mayfair Award.',
 ['On 2 December 2026 bulthaup Mayfair picked SAAR as the winner of its Future Kitchen brief. The tray went on show in the Mayfair showroom, and in the Atrium at London Met.',
  'The pots on the oak board are the working prototype: a hand-bent aluminium frame with 3D-printed containers, filled with real spices.'],
 figs(fig('saar/exhibit-close','Grey spice pots in a bent wire tray on an oak board. One pot is open and full of red chilli powder.','','bleed'),
      fig('saar/exhibit','The SAAR prototype on an oak board at the bulthaup showroom, with its label and a picture card.','On the island in the showroom, with its label.','w7'),
      fig('saar/exhibit-island','A white kitchen island in the bulthaup Mayfair showroom, with student projects laid out along it.','The Mayfair showroom on the day.','w5 low')))
b+=beat('The brief was a drawer with two valleys in it.',
 ['bulthaup’s prism drawer has a floor shaped like two Vs. Each is 95 mm wide and 20 mm deep. The question was what should live in it.',
  'I looked at how people really store things, in the showroom and in working kitchens. Spices kept coming up: loose jars, lids facing every way, and a walk back to the cupboard for each one.'],
 figs(fig('saar/visit-drawer','An oak drawer with rows of small glass spice jars lying at an angle.','Showroom drawer','w3 h'),
      fig('saar/visit-jars','Steel-topped glass grinders in a metal rack, filled with salts and seeds.','Showroom rack','w3 h low'),
      fig('saar/visit-kitchen','A restaurant prep counter with steel tubs of chopped vegetables and herbs.','Restaurant prep counter','w3 h'),
      fig('saar/visit-knives','Knives with red, green and yellow handles on a magnetic strip under a colour chart.','Colour codes on the wall','w3 h low')))
b+=beat('Four ideas for the drawer. The spice tray was the one to carry on.',
 ['All four use the double V to hold themselves in place. The tray was the only one that also earns its place outside the drawer: you lift it once and every spice comes with you.'],
 figs(*[fig(f'saar/concept-{i}',a,c,'w3 h'+(' pick' if i==4 else ''),frame=True) for i,a,c in [
  (1,'Line sketch of a chopping board with keels that sit in the drawer.','Chopping board'),(2,'Line sketch of a prep tray with a scale and three bowls.','Weighing tray'),
  (3,'Line sketch of bent wire cradles holding knives and tools.','Utensil cradle'),(4,'Line sketch of six round pots on one tray with a handle.','Spice tray, chosen')]]))
b+=beat('The first version worked in the drawer, but it felt like any organiser.',
 ['A folded steel tray, 189 by 285 mm, with six oak boxes. It fitted. It was also a product you could already buy.'],
 figs(fig('saar/box-concept','Render of a folded steel tray holding six oak boxes with steel labels.','Concept one, folded steel and oak','w7'),
      fig('saar/box-drawing','Dimensioned drawing of the folded tray from the front, top and side.','Its drawing','w5 low',frame=True)))
b+=beat('So I looked at how India already carries things.',
 ['The chai-glass carrier holds each glass in a ring of wire. The Mumbai tiffin has a handle that folds flat. The dabbawalas who deliver those tiffins read a short code painted on each lid.',
  'Rings, folding handle, coded lids. That became SAAR, which means “essence” in Hindi. I started bending wire the same week.'],
 figs(fig('saar/handle-sketch','Sketch showing a handle that folds left or right over two rows of pots.','The handle folds to either side','w4',frame=True),
      fig('saar/wire-test-3','A length of wire bent into a ring around a black flask.','Finding the ring size with a flask','w4 low'),
      fig('saar/wire-test-2','Fingers holding a small loop at the end of a wire.','First hinge, bent by hand','w4')))
b+=pull('Great design but unfortunately it is unmanufacturable on CNC wire bending machines. It has to be made from smaller parts and fabricated.',
 'A wire-bending manufacturer, replying to my first drawing. The “no” made it a better design.')
b+=beat('One impossible wire became four simple parts.',
 ['I redrew the frame so each piece is a bend a machine can make, then joined. It took five CAD versions in a day.'],
 '''    <ul class="parts">
      <li><b>Spine</b><span>× 1</span><span>264 mm long</span><span>Runs down the middle and carries the hinge</span></li>
      <li><b>Ring</b><span>× 6</span><span>82 mm inside</span><span>Holds one pot by its rim</span></li>
      <li><b>Cradle</b><span>× 3</span><span>179 × 48 mm</span><span>Follows the double V, so the tray cannot slide</span></li>
      <li><b>Handle</b><span>× 1</span><span>239 mm long</span><span>Folds flat so the drawer still shuts</span></li>
    </ul>
'''+figs(fig('saar/cad','Four CAD views of the wire frame with each part in its own colour.','Four parts, four colours','w5',frame=True),
      fig('saar/plan','Top view of six steel lids marked S-1 to B-6 around a central wire.','Plan: 179 × 264 mm, 3 mm rod','w7')))
b+=beat('I made it with a plywood rig, aluminium rod and a lot of patience.',
 ['The rig is cut to the drawer profile, so every cradle comes out the same. The rod is 3 mm aluminium, the clips and pots are 3D printed, and oak blocks stop the handle.'],
 figs(fig('saar/rig-template','Drawing of the bending template with the double V profile and its dimensions.','Template for the bending rig','w4',frame=True),
      fig('saar/rings','Three pairs of wire rings laid out on a table.','Rings, joined in pairs','w4 low'),
      fig('saar/pla-clips','Two wire rings closed with small printed clips.','Testing printed clips','w4'),
      fig('saar/frame','A hand lifting the folding handle of the finished wire frame, on blue paper.','The whole frame. The handle works.','w12'),
      fig('saar/first-fit','Six grey pots sitting in the wire frame, codes on their lids.','First time all six pots went in','w8 s4')))
b+='''  <section class="beat">
    <div class="say">
      <h2>In the drawer it disappears.</h2>
      <div class="txt"><p>Folded, the tray is 62 mm high and the drawer closes over it. Drag across to see it in steel and in walnut.</p></div>
    </div>
    <div class="figs"><div class="bleed"><div class="swap" style="margin-top:0">
      '''+img('saar/drawer-steel','Render of two spice trays in an open drawer with a steel insert.','100vw')+'''
      '''+img('saar/drawer-walnut','The same drawer with a walnut insert.','100vw',cls='over')+'''
      <input type="range" min="0" max="100" value="50" aria-label="Compare the steel drawer with the walnut drawer"><div class="rule"></div>
    </div><div class="swapcap"><span>Steel insert</span><span>Walnut insert</span></div></div></div>
  </section>

'''
b+=beat('Every lid has a code, and a tag you can tap.',
 ['The letter tells you the job the spice does in the pan. An NFC tag inside the lid opens a refill page on your phone, with sets for six cuisines.',
  '<p><a href="https://akusumwal.github.io/saar/">Open the SAAR refill app</a></p>'],
 '''    <div class="codes">'''+''.join(f'<p><b>{c}</b>{n}</p>' for c,n in [('S-1','Seeds'),('G-2','Ground'),('C-3','Colour'),('H-4','Heat'),('A-5','Aromatic'),('B-6','Blend')])+'''</div>
    <ul class="phones">'''+''.join('<li>'+img(f'saar/app-{i}',a,'(max-width: 48rem) 62vw, 24vw')+'</li>' for i,a in [(1,'App home screen: the six lids seen from above.'),(2,'App screen listing the Indian spice set.'),(3,'App screen showing the set in my drawer and how full each pot is.'),(4,'App screen with past refills.')])+'''</ul>
''')
b+=beat('One minute that explains the whole thing.',['I modelled and animated the film in Blender from the same CAD file.'],
 '''    <div class="figs"><figure class="bleed"><video controls preload="none" playsinline poster="../assets/img/saar/film.webp" width="1280" height="720" aria-label="One minute film showing how SAAR works"><source src="../assets/video/saar-film.mp4" type="video/mp4"></video></figure></div>
''')
b+=beat('What I would do next.',
 ['Weld the frame in stainless steel, spin the pots in steel, and try turned wood inside the lids so they are warmer to pick up.',
  'What I will keep: the future is not only technology. It is bringing old, traditional things to life with the person who uses them in mind.'],
 figs(fig('saar/hero','Render of the steel spice tray on a dark worktop with its handle up.','','bleed')))
page('saar','SAAR, a spice tray','SAAR','A spice tray that sits in the drawer, then lifts out and comes with you to the hob.',
 'SAAR is a wire spice tray for the bulthaup prism drawer. Winner of the bulthaup Mayfair Award 2026.',
 [('Brief','bulthaup Future Kitchen, BA Year 2'),('When','September to December 2026'),('Result','Winner, bulthaup Mayfair Award'),('Made with','Rhino, Blender, hand-bent aluminium, 3D printing')],
 b,'saar/exhibit-cut','The SAAR prototype: grey pots in a wire tray.',' data-size=".7" data-small=".5"',og='saar/hero')

# ---------------- TABLE
b=beat('Down for coffee, up for dinner.',
 ['The client is a chef who wanted one table to do several jobs. Shut, it is a coffee table at 450 mm. Lift the top and it rises to 600 mm and moves towards you, so you can sit on the sofa and eat or work without bending over.'],
 figs(fig('table/raised','The coffee table with its top raised on black metal arms, in front of blue and grey armchairs.','','bleed'),
      fig('table/laptop','A laptop on the raised table top.','High enough to work at','w5'),
      fig('table/front','The coffee table closed, showing the red, black and blue inlay on its front.','Closed: no sign of the mechanism','w7 low')))
b+=beat('Each sketch went back to the client.',
 ['We went from bulky to simple. After the second round we agreed on less storage and a smaller body that would fit with the furniture already in the room.'],
 figs(fig('table/sketch-5','Sketchbook page with four variations of the table and handwritten notes.','Too much going on','w3 h',frame=True),
      fig('table/sketch-1','Sketchbook page with early table shapes and notes.','Sliding tops, folding ends','w3 h low',frame=True),
      fig('table/sketch-2','Sketchbook page that merges ideas after talking to the client.','What the client wanted','w3 h',frame=True),
      fig('table/sketch-4','Pencil drawing titled Final Design, showing the table with its inlay.','The one we chose','w3 h low pick',frame=True)))
b+=beat('The red circle is let into the wood.',
 ['I wanted something graphic on a plain box, and the Bauhaus gave me a circle, a square and some lines. The shapes are laser-cut from offcut acrylic. The pockets are cut by CNC router, so the plastic sits level with the timber.'],
 figs(fig('table/cnc','The front panel on a workbench with a circle, bars and a square routed into it.','Pockets, straight off the router','w5'),
      fig('table/inlay','Red circle, black bars and a blue square fitted into the wooden panel.','First fit','w7 low'),
      fig('table/corner','Corner of the finished table: brass rod handle at one end and the inlay on the front.','Finished','w7'),
      fig('table/acrylic','Sheets of yellow, red and blue acrylic in a storage rack.','Offcuts, before','w5 low')))
b+=beat('Built in a school workshop, one joint at a time.',
 ['The body went together dry first, then with glue. The top is birch inside a sapele frame, pulled square with a band clamp.'],
 figs(fig('table/carcass','The table body standing on its end, fitted together dry.','Dry fit','w4'),
      fig('table/frame','A dark hardwood frame held square with a strap clamp.','Frame in the clamp','w4 low'),
      fig('table/sanding','Fingers sanding the edge of a drawer with yellow sandpaper.','80 grit, then finer','w4'),
      fig('table/outside','The finished body and top outside in the sun, before the legs went on.','Outside, before its legs','w9')))
b+=beat('It had to hold 30 kg with the top up.',
 ['That was the number in my specification, so I loaded it. Gas struts take the weight of the top on the way up and slow it on the way down.'],
 figs(fig('table/lift','Side view of the raised top with its black arms and gas strut.','Arms and gas strut','w8'),
      fig('table/load','A heavy dumbbell resting on the end of the table top.','Testing with a dumbbell','w4 low')))
b+=beat('Storage where you would reach for it.',
 ['Under the top there is one big tray. At each end there is a drawer, with a brass rod held by brackets I 3D printed.'],
 figs(fig('table/drawer','An open drawer with two design books inside and a brass handle.','','w7'),
      fig('table/storage','Looking down into the storage space, with books and paper inside.','','w5 low'),
      fig('table/end','End view of the table with its drawer and brass handle.','','w5'),
      fig('table/workshop','The finished table on a workbench with a drawer open.','','w7 low')))
b+=beat('What I would change.',
 ['The lift mechanism is heavy. I would design my own, and take weight out of the body too. What it taught me has stayed: good design is about solving problems in a simple way.',
  'It was shown at the End of Year 13 Exhibition at Dover Grammar School for Boys in 2024. The 3D model at the top of this page is rebuilt from my drawings and photos.'])
page('table','Lift-top coffee table','Coffee table','A coffee table whose top lifts up to become a desk or a dinner table.',
 'A coffee table that lifts to dining height, with Bauhaus inlay and two drawers. Designed and made by hand.',
 [('Brief','A-Level Design and Technology, for a real client'),('When','2023 to 2024'),('Size','900 × 500 mm top, 450 mm high, 600 mm raised'),('Made with','Pine body, sapele and birch top, acrylic, hairpin legs. Fusion 360, CNC, laser cutting')],
 b,'table/cut-raised','The coffee table with its top raised.',' data-size=".76" data-small=".46"')

# ---------------- CUP
b=beat('Five handles before the right one.',
 ['The body was easy: a cylinder. The handle took five goes in Rhino. A bar and a cone, a ball on a tall cone, a bar and a ball. The last one is a ball sitting on a small cone, and you can hold it with two fingers.'],
 view('iterations','The five iterations, from my CAD file. Drag to turn them.'))
b+=beat('It starts as something you can sand.',
 ['I 3D printed the cup as a master and sanded the layer lines away, because plaster copies everything, scratches included.'],
 figs(fig('cup/master','White 3D-printed cup with a ball and cone handle, beside a piece of sandpaper.','The master','w7'),
      fig('cup/card-model','A skeleton cup made from thin curved ribs.','An early rib model','w5 low')))
b+=beat('Then it goes into plaster, one half at a time.',
 ['Half the master is bedded in clay and plaster is poured over the other half. Turn it over, take out the clay, pour again. The foot is hollow underneath, so it needs a third piece.'],
 figs(fig('cup/plaster-setup','The cup master half buried in clay with a plaster board standing next to it.','Bedded in clay','w6'),
      fig('cup/mould-half','Half of the master sitting in a block of set plaster.','First half set','w6 low'),
      fig('cup/plaster-pour','Plaster powder being poured into a bowl of water.','Mixing','w4'),
      fig('cup/strapped','A closed plaster mould tied with black straps.','Strapped shut for pouring','w8')))
b+=beat('The first mould taught me what the second one needed.',
 ['The halves of the first mould slipped, so the seams showed. The second has proper keys that lock the three parts together, and it casts about four cups a day.'],
 figs(fig('cup/mould-first','A rough three-part plaster mould with chipped edges.','First mould','w6'),
      fig('cup/moulds','A clean three-part plaster mould with round keys.','Second mould','w6 low pick'),
      fig('cup/in-mould','A freshly cast cup sitting in its open mould.','Out of the mould','w8 s4')))
b+=beat('The handles kept falling off.',
 ['A solid ball of clay is heavy and shrinks more slowly than a thin wall. I made the ball and the cone hollow, with a pin hole to let the air out, and they stayed on.'],
 figs(fig('cup/casts','Two rough cast cups, one with its handle broken off.','Broken','w5'),
      fig('cup/greenware','A dry cast cup with its ball and cone handle in one piece.','Whole','w7 low')))
b+=beat('Sponge, spray, fire.',
 ['Seams are wiped down with a damp sponge, then the glaze is sprayed on a turntable so it goes on evenly.'],
 figs(fig('cup/sponging','A yellow sponge on a tool smoothing the rim of a cup.','','w4'),
      fig('cup/wheel','An unglazed cup on a potter’s turntable.','','w4 low'),
      fig('cup/spray','A spray gun aimed at the cup on its turntable.','','w4'),
      fig('cup/pair','Two glazed white cups on a glass table, with a steel rule in front.','Two test cups after firing. One lost its cone and one its whole handle, so there is still work to do.','w12')))
b+=beat('What I would change.',
 ['Give the clay longer to dry. Most of what broke, broke because I rushed. Then colour: red, yellow, blue and black glazes. You can try some of those at the top of this page.'])
page('cup','Espresso cup','Espresso cup','A cylinder, a ball and a cone, slip-cast in one go.',
 'A Bauhaus-inspired espresso cup with a ball and cone handle, slip-cast in a three-part plaster mould.',
 [('Brief','Digital ceramics, BA Year 1'),('When','2026'),('Made with','Rhino, 3D-printed master, three-part plaster mould, slip casting, sprayed white glaze')],
 b,'cup/cut-greenware','The espresso cup with its ball and cone handle.',' data-size=".62" data-small=".44"')

# ---------------- LAMP
b=beat('I designed it in card first.',
 ['Nine circles of coloured card on bent rod. Card is quick, so I could move a colour, stand back, and move it again. This is where the gaps, the overlaps and the order of the colours were decided.'],
 figs(fig('lamp/card-front','Card model of the lamp: yellow, dark green and pale blue circles on a thin frame.','Card model, front','w5'),
      fig('lamp/card-angle','The card model seen from an angle, showing the discs on each side.','And from the side','w5 s8 low'),
      fig('lamp/mockups','Discs of white, pink, grey and green materials laid on a dark blue folder.','Trying materials','w8')))
b+=beat('The frame is drawn with rod.',
 ['Three square loops, joined by uprights. The first ones were copper-coloured rod, bent over a former and soldered. The finished lamp uses steel.'],
 figs(fig('lamp/rods-bent','Three square loops of copper-coloured rod on a wooden bench.','Three loops','w4'),
      fig('lamp/rods','A tall open frame made from bent copper-coloured rod.','Test frame','w4 low')))
b+=beat('From flat sheet to nine discs.',
 ['Each disc is cut on the hand shears and rounded on the belt sander. The outside is painted. The inside stays bare, so the metal throws the light back.'],
 figs(fig('lamp/shears','A piece of sheet metal in the jaws of blue bench shears.','Cutting','w5'),
      fig('lamp/sander','A metal disc being rounded on a belt sander.','Rounding','w7 low')))
b+=beat('A black clip the size of a coin does all the joining.',
 ['No screws show from the front. I 3D printed a round clip that grips two rods where they cross, and the disc sits on its face. One shape, used all over the lamp.'],
 figs(fig('lamp/clips','Backs of the metal discs, each with a black round clip holding crossed steel rods.','','bleed'),
      fig('lamp/clips-row','Nine black clips threaded on a rod like beads.','One batch','w6'),
      fig('lamp/inside','Inside the lamp: a candle bulb, its black holder and the steel rods.','Holding the bulb too','w6 low')))
b+=beat('Finished.',
 ['Blue, green and yellow, painted by hand so you can see the brush. Next I would like a smoother paint finish and a neat way to fix it to the wall.'],
 figs(fig('lamp/cut','The finished lamp: blue, green and yellow metal discs on a steel rod frame.','','w5',tint=True),
      fig('lamp/above','Looking down into the lamp at the bulb and the steel frame.','From above','w7 low')))
page('lamp','Wall sconce','Wall sconce','Nine painted discs around one bulb, for soft light at home.',
 'A wall light made from nine painted metal discs on a bent steel frame, held by 3D-printed clips.',
 [('Brief','Wall lighting, BA Year 1'),('When','2026'),('Made with','Sheet metal, steel rod, 3D-printed clips, paint. Card models and Rhino')],
 b,'lamp/cut','The finished lamp with blue, green and yellow discs.',' data-size=".76" data-small=".46"')

# ---------------- TREE
b=beat('The brief was to do more with less.',
 ['Simple Systems asks for useful furniture from ordinary timber, in the spirit of Ishinomaki Lab. So: standard sections, straight cuts, no joints a beginner could not make.',
  'I drew a coat stand that branches like a tree. Low hooks for a bag or a child’s coat, high ones for yours.'],
 figs(fig('tree/sketches','Three line sketches of coat stands with branching hooks.','','w12',frame=True)))
b+=beat('A small model showed me the weak spot.',
 ['At 1:5 the hooks were fixed to the sides of the post. They looked fine and snapped straight off. On the front and back faces there is more wood to glue to, so I moved them.'],
 figs(fig('tree/models-2','Thin strips of wood on a cutting mat, being assembled into a small model.','Building at 1:5','w5'),
      fig('tree/model','A small pale model of the coat stand against a black background.','Hooks on the sides','w3 s6 low h'),
      fig('tree/models-1','A small model of the coat stand against a concrete wall.','Still on the sides','w3 h')))
b+=beat('Nine pieces of wood.',
 ['One post, seven hooks, one base. Cut, sand, lay it all out, glue, then two pins in each hook to hold it while the glue goes off.'],
 '''    <ul class="parts">
      <li><b>Post</b><span>× 1</span><span>20 × 32 × 1250 mm</span><span>Leans on the wall</span></li>
      <li><b>Hook</b><span>× 7</span><span>20 × 20 × 120 mm</span><span>Three level, four at 45 degrees</span></li>
      <li><b>Base</b><span>× 1</span><span>8 × 70 × 300 mm</span><span>Stops it turning</span></li>
    </ul>
'''+figs(fig('tree/timber','Five lengths of timber on a workbench.','Timber','w12'),
      fig('tree/making-1','A square wooden hook resting on sandpaper.','Sand','w4'),
      fig('tree/making-2','The post and hooks laid out on a bench.','Lay out','w4 low'),
      fig('tree/making-4','A nail gun fixing a hook to the post.','Pin','w4'),
      fig('tree/joint','Close view of a hook with two small pins in it.','Two pins, then the glue does the work','w8 s4')))
b+=beat('Seven hooks, both faces.',
 ['Front and back alternate as you go up, so coats do not fight for the same space.'],
 figs(fig('tree/hooks','Looking up the finished coat stand at its hooks.','','w6'),
      fig('tree/front','The finished coat stand against a white wall.','','w6 low')))
b+=beat('What I would change.',
 ['Move the base board to the front so the post can sit closer to the wall, fill the pin holes, and stain the hooks a colour. The model at the top has a few to try.'],
 figs(fig('tree/detail','The foot of the coat stand where the post meets the base board.','The base today','w8 s4')))
page('tree','Daily Tree, a coat stand','Daily Tree','A coat stand made from nine straight pieces of wood.',
 'Daily Tree is a leaning coat stand made from nine straight cuts of timber, glue and pins.',
 [('Brief','Simple Systems, BA Year 1'),('When','2026'),('Size','1250 mm tall, 300 mm wide'),('Made with','Softwood, glue, nail gun. 1:5 models and Rhino')],
 b,'tree/cut','The Daily Tree coat stand.',' data-size=".84" data-small=".52"')

# ---------------- LEFTOVERS
hero='''<section class="open" data-field="left">
    <header>
      <h1>London Leftovers</h1>
      <p class="lead">Things London has finished with, and what they could do next. This one is still on the bench.</p>
    </header>
    <div style="align-self:end;grid-row:2 / 4;margin:3rem calc(-1 * var(--edge)) 0">'''+img('leftovers/holds-cut','Six old climbing holds in a row: yellow, black, spotted purple, green, yellow and red.','100vw',True)+'''</div>
  </section>'''
b=beat('Three places in London gave me what they were about to throw away.',
 ['The brief is reuse and recycle, so I started by asking. The Castle Climbing Centre had holds too worn to climb on. The Bike Project had a donated bike past saving. Raeburn, the fashion studio, had hangers, lanyards and fabric.'],
 figs(fig('leftovers/bag','A bright orange bag full of old climbing holds in many colours.','Holds from The Castle Climbing Centre','w5'),
      fig('leftovers/bike','An old mountain bike on a stand in a bike workshop.','A bike from The Bike Project','w7 low'),
      fig('leftovers/bike-parts','The same bike taken apart on the floor.','The same bike, an afternoon later','w7'),
      fig('leftovers/hangers','Black clothes hangers and printed lanyards on camouflage fabric.','Hangers and lanyards from Raeburn','w5 low')))
b+=beat('The plan: one new piece of hardwood each.',
 ['Each object keeps its marks and its colour. I add a single part, cut from hardwood offcuts in our workshop, that gives it a new job.',
  'I am testing which objects need the least added to them. This page will grow as the work does.'],
 figs(fig('leftovers/holds-wide','Six climbing holds lined up on a white bench below a bookshelf.','','bleed')))
page('left','London Leftovers','London Leftovers','','An ongoing reuse project with objects from The Bike Project, The Castle Climbing Centre and Raeburn.',
 [('Brief','Reuse and Recycle, BA Year 2'),('When','November 2026, in progress'),('With','The Bike Project, The Castle Climbing Centre, Raeburn')],
 b,'leftovers/holds-cut','',hero=hero)

# ---------------- HOME
def piece(id,h,p,meta,right=False,attrs='',still='',alt=''):
    w,hh=Image.open(f'{R}assets/img/{still}.webp').size
    return f'''  <section class="piece{' r' if right else ''}" data-field="{id}" data-obj="{id}"{attrs}>
    <div class="hold">
      <canvas class="stage" aria-hidden="true"></canvas>
      <img class="still" src="assets/img/{still}.webp" width="{w}" height="{hh}" alt="{alt}" loading="lazy">
      <div class="say">
        <h2>{h}</h2>
        <p>{p}</p>
        <p class="meta">{meta}</p>
        <a class="go" href="work/{FILE[id]}.html">See how it was made {ARROW}</a>
      </div>
    </div>
  </section>

'''
reel=[('cup/plaster-setup','The cup master half buried in clay.','Bedding the cup master in clay'),('table/cnc','Routed pockets in a wooden panel.','Pockets for the inlay'),('saar/frame','A hand lifting the handle of a wire frame.','The spice tray handle, first try'),('lamp/clips','Backs of metal discs with black clips.','Clips that hold the lamp together'),('tree/making-4','A nail gun fixing a hook.','Pinning a hook'),('cup/strapped','A plaster mould tied with straps.','A mould, strapped for pouring'),('table/sanding','Fingers sanding a drawer edge.','Drawer edge, 80 grit'),('saar/rings','Pairs of wire rings.','Six rings before joining'),('lamp/shears','Sheet metal in bench shears.','Cutting discs'),('cup/sponging','A sponge smoothing the rim of a cup.','Taking off the seam')]
home=head(f'{NAME}, product and furniture designer',f'Portfolio of {NAME}, a second-year Product and Furniture Design student in London. Winner of the bulthaup Mayfair Award 2026.','','saar/hero')+f'''<script type="module" src="assets/js/home.js"></script>
</head>
<body>
{bar('',True)}
<main id="main">
  <section class="hero" data-field="saar">
    <canvas class="stage" aria-hidden="true"></canvas>
    <img class="still" src="assets/img/saar/exhibit-cut.webp" width="961" height="499" alt="">
    <h1>{NAME} makes objects that <span class="nb"><a href="work/saar.html" data-obj="saar" class="on">fold</a>,</span> <span class="nb"><a href="work/coffee-table.html" data-obj="table">lift</a>,</span> <span class="nb"><a href="work/espresso-cup.html" data-obj="cup">stack</a>,</span> <a href="work/wall-sconce.html" data-obj="lamp">turn</a> and <span class="nb"><a href="work/daily-tree.html" data-obj="tree">lean</a>.</span></h1>
    <div class="foot">
      <p>Product and Furniture Design student in London. Winner of the bulthaup Mayfair Award 2026.</p>
      <button class="play" type="button"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="3" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M7 5v14M17 5v14"/></svg><span>Pause</span></button>
    </div>
  </section>

  <div id="work"></div>
'''
home+=piece('saar','SAAR','Six spices in one wire tray. It sits in the drawer and lifts out to the hob.','Winner, bulthaup Mayfair Award 2026',still='saar/exhibit-cut',alt='The SAAR spice tray prototype.',attrs=' data-size=".9" data-small=".56"')
home+=piece('table','Coffee table','The top lifts up and comes towards you, for dinner on the sofa.','Made for a chef, 2024',True,still='table/cut-raised',alt='The coffee table with its top raised.',attrs=' data-size=".86" data-small=".5"')
home+=piece('cup','Espresso cup','A cylinder, a ball and a cone, cast in plaster moulds I made myself.','Slip-cast ceramic, 2026',still='cup/cut-greenware',alt='The espresso cup.',attrs=' data-size=".8" data-small=".48"')
home+=piece('lamp','Wall sconce','Nine painted metal discs around one bulb.','Sheet metal and steel rod, 2026',True,still='lamp/cut',alt='The wall sconce.',attrs=' data-size=".8" data-small=".5"')
home+=piece('tree','Daily Tree','A coat stand you could build in an afternoon, from nine straight cuts.','Timber, 2026',still='tree/cut',alt='The Daily Tree coat stand.',attrs=' data-size=".88" data-small=".54"')
home+=f'''  <section class="bench" data-field="left">
    <div class="in">
      <h2>London Leftovers</h2>
      <div class="txt"><p>On the bench now. Old climbing holds, a dead bike and a box of clothes hangers, each waiting for one new piece of hardwood.</p><a class="go" href="work/london-leftovers.html">See where it is up to {ARROW}</a></div>
    </div>
    {img('leftovers/holds-cut','Six old climbing holds in a row, in bright colours.','(max-width: 48rem) 165vw, 100vw',root='')}
    <div class="shelf"></div>
  </section>

  <section class="strip" aria-labelledby="making">
    <div class="top"><h2 id="making">Most of my time goes into the bits you never see.</h2><p>Moulds, rigs, clips, test pieces and a fair amount of sanding.</p></div>
    <ul class="reel" tabindex="0" aria-label="Photos from the workshop. Scroll sideways.">
'''+''.join(f'      <li>{img(p,a,"60vh",root="")}<p>{c}</p></li>\n' for p,a,c in reel)+f'''    </ul>
  </section>

  <section class="also">
    <h2>Smaller things</h2>
    <ul>
      <li>{img('more/shelf-model','A strip of pale wood bent into a loop to make a small wall shelf.',root='')}<h3>Bent shelf</h3><p>Model for a wall shelf made from one looping strip. BA Year 1.</p></li>
      <li>{img('more/space-model','Architectural model of two shipping containers around a terrace.',root='')}<h3>Container sixth form</h3><p>Model of a study space made from shipping containers. A-Level.</p></li>
      <li>{img('more/desk-tidy','A laser-cut wooden desk organiser with small drawers.',root='')}<h3>Desk tidy</h3><p>Laser-cut, slotted together. A-Level.</p></li>
    </ul>
  </section>

  <section class="about" id="about">
    <div class="grid">
      <h2>I think with my hands first, then the computer.</h2>
      <div class="big">
        <p>I’m a second-year Product and Furniture Design student at London Metropolitan University. I go from sketch to CAD to something you can pick up, as fast as I can, because the object always tells me what I got wrong.</p>
        <p>I have also spent more than three years on hotel front desks and behind bars. It taught me to listen to people, explain things clearly and stay calm when it gets busy.</p>
        <p>I’m looking for experience in a furniture, product or interiors studio.</p>
      </div>
      <figure>{img('more/year1','A table covered with a year of projects: the lamp, coat stand, cups, moulds, bent wood shelf and sketchbooks.',root='')}<figcaption>Everything I made in my first year, on one table.</figcaption></figure>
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
