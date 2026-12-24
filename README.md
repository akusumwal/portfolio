# Portfolio

The website is plain HTML, CSS and JavaScript. Two small Python scripts write the pages, so text lives in one place.

## Change something

| I want to change | Open | Then |
| --- | --- | --- |
| Name, email or LinkedIn | `build/settings.py` | rebuild |
| Any words, photos or captions | `build/pages.py` | rebuild |
| The object the home page opens on | `START` in `build/pages.py` | rebuild |
| Project colours | top of `assets/css/site.css` | nothing |
| Colour options on a 3D model | `ways` lists in `assets/js/objects.js` | nothing |
| How a model moves | `pose` in `assets/js/objects.js` | nothing |

Rebuild: `python3 build/pages.py` (needs Python with Pillow: `pip install pillow`).
If you edit on github.com you do not need to: the site rebuilds itself when a change reaches `main`.

Do not edit `index.html`, `404.html` or `work/*.html` by hand. They are overwritten on the next rebuild.

## Add a photo

1. Save it as WebP, about 1600 px wide, in `assets/img/<project>/`.
2. In `build/pages.py` add `fig('project/name', 'What the photo shows', 'Caption', 'w7')`.
   `w7` is the width in twelfths of the page. `low` drops it down a little. `bleed` goes edge to edge.

## Look at it on your computer

`python3 -m http.server` in this folder, then open http://localhost:8000. Opening the file directly will not load the 3D models.

## Made with

[three.js](https://threejs.org) (MIT) and the [Archivo](https://github.com/Omnibus-Type/Archivo) typeface (OFL).
