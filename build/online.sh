#!/bin/sh
# Builds the pages and puts only the website files in _site. Web hosts run this.
set -e
pip install pillow
python3 build/pages.py
rm -rf _site && mkdir _site
cp -r index.html 404.html work assets _site/
