import os,html,re
from PIL import Image
from settings import NAME, EMAIL, LINKEDIN, SITE, SUB, ASK
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))+'/'
ARROW='<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M4 12h16M13 5l7 7-7 7"/></svg>'
FAV="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 32 32'%3E%3Crect width='32' height='32' rx='7' fill='%23f3a712'/%3E%3Ccircle cx='21' cy='12' r='6' fill='%2317191b'/%3E%3Cpath d='M21 17l6 10H15z' fill='%2317191b'/%3E%3Crect x='6' y='6' width='7' height='21' fill='%2317191b'/%3E%3C/svg%3E"
def img(p,alt,sizes='(max-width: 48rem) 100vw, 50vw',eager=False,cls='',root='../'):
    f=f'{R}assets/img/{p}.webp'; w,h=Image.open(f).size
    ss=''
    if os.path.exists(f'{R}assets/img/{p}-800.webp'):
        ss=f' srcset="{root}assets/img/{p}-800.webp 800w, {root}assets/img/{p}.webp {w}w" sizes="{sizes}"'
    return f'<img src="{root}assets/img/{p}.webp"{ss} width="{w}" height="{h}" alt="{html.escape(alt)}"'+(' fetchpriority="high"' if eager else ' loading="lazy" decoding="async"')+(f' class="{cls}"' if cls else '')+'>'
SZ={'w3':'(max-width: 48rem) 50vw, 25vw','w4':'(max-width: 48rem) 100vw, 33vw','w5':'(max-width: 48rem) 100vw, 42vw','w7':'(max-width: 48rem) 100vw, 58vw','w8':'(max-width: 48rem) 100vw, 66vw','w9':'(max-width: 48rem) 100vw, 75vw','w12':'100vw','bleed':'100vw'}
def fig(p,alt,cap='',cls='',frame=False,tint=False):
    sz=next((SZ[c] for c in cls.split() if c in SZ),'(max-width: 48rem) 100vw, 50vw')
    i=img(p,alt,sz)
    if frame: i=f'<div class="frame">{i}</div>'
    if tint: i=f'<div class="tint">{i}</div>'
    return f'      <figure{f" class={chr(34)}{cls}{chr(34)}" if cls else ""}>{i}'+(f'<figcaption>{cap}</figcaption>' if cap else '')+'</figure>\n'
def figs(*f): return '    <div class="figs">\n'+''.join(f)+'    </div>\n'
def row(*f,cols=None,ratio='1',line=False,one=False):
    # a tight row of equal pictures: row(fig(...), fig(...)); line=True keeps drawings whole, one=True stacks on phones
    return f'    <div class="row{" line" if line else ""}{" one" if one else ""}" style="--c:{cols or len(f)};--r:{ratio}">\n'+''.join(f)+'    </div>\n'
def beat(h,txt='',rest='',field=''):
    ps=''.join(f'<p>{t}</p>' if not t.startswith('<') else t for t in (txt if isinstance(txt,list) else [txt]) if t)
    return f'''  <section class="beat">
    <div class="say">
      <h2>{h}</h2>
      <div class="txt">{ps}</div>
    </div>
{rest}  </section>

'''
def pull(q,p): return f'  <section class="pull">\n    <blockquote>“{q}”</blockquote>\n    <p>{p}</p>\n  </section>\n\n'
def view(obj,cap,size='.9',small='.95',way='',still='',field=''): return f'    <div class="view"{f" data-field={field}" if field else ""} data-obj="{obj}" data-size="{size}" data-small="{small}"{f" data-way={chr(34)}{way}{chr(34)}" if way else ""}><canvas class="stage" tabindex="0" role="img" aria-label="3D model. Drag, or use the arrow keys, to turn it."></canvas><img class="still" src="../assets/img/{still}.webp" alt="" loading="lazy"><p>{cap}<span class="hint"> Drag to turn them.</span></p></div>\n'
def scene(id,h,steps,still,attrs=''):
    w,hh=Image.open(f'{R}assets/img/{still}.webp').size
    li=''.join(f'        <li><b>{a}<span>{n}</span></b><p><span>{t}</span></p></li>\n' for a,n,t in steps)
    return f'''  <section class="scene" data-obj="{id}" style="--n:{len(steps)}"{attrs}>
    <div class="hold">
      <canvas class="stage" aria-hidden="true"></canvas>
      <img class="still" src="../assets/img/{still}.webp" width="{w}" height="{hh}" alt="" loading="lazy">
      <h2>{h}</h2>
      <ol>
{li}      </ol>
    </div>
  </section>

'''
def poster(id,x,y,s,mx,my,ms,root='../',alt='',first=False):
    # the object's first frame as a picture, exactly where the 3D will appear; it shows until the 3D is ready, or for good if there is no 3D
    return f'<div class="poster" style="--x:{x};--y:{y};--s:{s};--mx:{mx};--my:{my};--ms:{ms}"><img src="{root}assets/img/poster/{id}.webp" width="1400" height="1400" alt="{html.escape(alt)}" {"fetchpriority=high" if first else "loading=lazy"}></div>'
MODEL={'saar':'saar','table':'coffee-table','cup':'cup','lamp':'sconce','shelf':'','tree':'daily-tree'}
def early(root,script,model):
    # fetch the 3D parts side by side instead of one after another
    return ''.join(f'<link rel="modulepreload" href="{root}assets/{p}.js">\n' for p in ('js/stage','js/objects','js/shelf','vendor/three.bundle'))+(f'<link rel="preload" href="{root}assets/models/{MODEL[model]}.glb" as="fetch" crossorigin>\n' if MODEL[model] else '')
def num(attrs,k,d):
    m=re.search(rf'data-{k}="([^"]+)"',attrs); return m[1] if m else d
def head(title,desc,root,path=''):
    return f'''<!doctype html>
<html lang="en-GB">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:type" content="website">
<meta property="og:url" content="{SITE}{path}">
<meta property="og:image" content="{SITE}assets/img/share.jpg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<link rel="canonical" href="{SITE}{path}">
<link rel="icon" href="{FAV}">
<link rel="preload" href="{root}assets/fonts/archivo.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{root}assets/css/site.css">
<noscript><style>.still {{ display: block; }} .play, .dials, .hint {{ display: none; }}</style></noscript>
'''
# The logo, drawn into the page so it takes each page's text colour. To change it, replace build/logo.svg (fill="currentColor")
LOGO=re.sub(r'<title>.*?</title>| (?:width|height)="[^"]*"','',open(R+'build/logo.svg').read().strip()).replace('<svg ','<svg aria-hidden="true" ',1)
def bar(root,home=False,first=''):
    h='' if home else 'index.html'
    return f'''<a class="skip" href="#main">Skip to the work</a>
<header class="bar"{f' data-field="{first}"' if home else ''}>
  <a class="logo" href="{root}index.html" aria-label="{NAME}, home">{LOGO}</a>
  <nav aria-label="Main"><a href="{root}index.html#work">Work</a><a href="{root}index.html#about">About</a><a href="#contact">Contact</a></nav>
</header>
'''
NEXT={'saar':('table','Coffee table'),'table':('cup','Espresso cup'),'cup':('lamp','Wall sconce'),'lamp':('shelf','Bent wood shelf'),'shelf':('tree','Daily Tree'),'tree':('left','London Leftovers'),'left':('saar','SAAR')}
FILE={'saar':'saar','table':'coffee-table','cup':'espresso-cup','lamp':'wall-sconce','shelf':'bent-wood-shelf','tree':'daily-tree','left':'london-leftovers'}
def page(id,title,h1,lead,desc,facts,body,still,still_alt,attrs='',og=None,hero=None):
    f=''.join(f'<div><dt>{a}</dt><dd>{b}</dd></div>' for a,b in facts)
    n,nt=NEXT[id]
    pre=early('../','project',id) if hero is None else ''
    if hero is None:
        hero=f'''<section class="open" data-field="{id}" data-obj="{id}"{attrs}>
    <canvas class="stage" tabindex="0" role="img" aria-label="3D model of the {h1}. Drag, or use the arrow keys, to turn it."></canvas>
    {poster(id,num(attrs,'x',.2),num(attrs,'y',-.02),num(attrs,'size',.72),0,num(attrs,'sy',.045),num(attrs,'small',.94),alt=still_alt,first=True)}
    <header>
      <h1>{h1}</h1>
      <p class="for">{SUB[id]}<span>{ASK[id]}</span></p>
      <p class="lead">{lead}</p>
    </header>
    <div class="dials"></div>
  </section>'''
    t=head(f'{title} by {NAME}',desc,'../',f'work/{FILE[id]}.html')+pre+('<script type="module" src="../assets/js/project.js"></script>\n' if 'data-obj' in hero+body or 'class="swap"' in body else '')+f'''</head>
<body data-field="{id}">
{bar('../')}
<main id="main">
  {hero}

  <dl class="facts">{f}</dl>

{body}</main>

<nav aria-label="Next project"><a class="next" data-field="{n}" href="{FILE[n]}.html"><span>Next project</span><strong>{nt} {ARROW}</strong></a></nav>
<footer class="close" id="contact"><span>{NAME}</span><a href="mailto:{EMAIL}">{EMAIL}</a><a href="{LINKEDIN}">LinkedIn</a><a href="../index.html#work">All work</a></footer>
</body>
</html>
'''
    open(f'{R}work/{FILE[id]}.html','w').write(t)
