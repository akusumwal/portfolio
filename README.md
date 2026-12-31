# Portfolio

The website is plain HTML, CSS and JavaScript. Two small Python scripts write the pages, so text lives in one place.

## Change something

| I want to change | Open | Then |
| --- | --- | --- |
| Name, email or LinkedIn | `build/settings.py` | rebuild |
| The line under each project’s name, what its brief asked for, and the London Leftovers links | `SUB`, `ASK` and `LINKS` in `build/settings.py` | rebuild |
| The logo at the top of every page | `build/logo.svg` | rebuild |
| Any words, photos or captions | `build/pages.py` | rebuild |
| The object the home page opens on | `START` in `build/pages.py` | rebuild |
| Project colours | top of `assets/css/site.css` | nothing |
| Colour options on a 3D model | `ways` lists in `assets/js/objects.js` | nothing |
| The bent wood shelf in 3D | `assets/js/shelf.js` (drawn in code, so the wood can bend) | nothing |
| How a model moves | `pose` in `assets/js/objects.js` | nothing |

Rebuild: `python3 build/pages.py` (needs Python with Pillow: `pip install pillow`).
If you edit on github.com you do not need to: the site rebuilds itself when a change reaches `main`.

Do not edit `index.html`, `404.html` or `work/*.html` by hand. They are overwritten on the next rebuild.

## Add a photo

1. Save it as WebP, about 1600 px wide, in `assets/img/<project>/`.
2. In `build/pages.py` add `fig('project/name', 'What the photo shows', 'Caption', 'w7')`.
   `w7` is the width in twelfths of the page. `low` drops it down a little. `bleed` goes edge to edge.

## The PDF portfolio

`build/pdf.py` makes a 29-page A4 PDF from the same photos, for applications that ask for one. `build/pdf.py short` makes a 16-page one with SAAR, the coffee table and the shelf, for emailing a studio. The steps are at the top of that file. The words in it are separate from the website, so change them there too.

## Put it online

**Cloudflare Pages** is free and works while this repository stays private.

1. Make a free account at [dash.cloudflare.com](https://dash.cloudflare.com), then open Workers & Pages and choose Create application.
2. At the bottom of that page follow the link to Pages, then choose Import an existing Git repository.
3. When GitHub asks, give access to this repository only.
4. Pick a project name. It becomes the address: `name.pages.dev`.
5. Set the production branch to `main`, the build command to `sh build/online.sh` and the output directory to `_site`. Save and deploy.
6. Put the new address in `SITE` in `build/settings.py`, so shared links show the right picture.

After that, every change that reaches `main` goes online by itself.

**GitHub Pages** also works, but on a free account only if the repository is public.
In Settings, Pages, set Source to GitHub Actions, then run the Site action once.

## Look at it on your computer

`python3 -m http.server` in this folder, then open http://localhost:8000. Opening the file directly will not load the 3D models.

## Made with

[three.js](https://threejs.org) (MIT) and the [Archivo](https://github.com/Omnibus-Type/Archivo) typeface (OFL).
