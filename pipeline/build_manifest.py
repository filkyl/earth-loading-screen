import json
from wiki_client import get_article
from parser import parse

def build():
    title = 'https://en.wikipedia.org/wiki/Earth'
    html = get_article(title)
    images = parse(html)
    data = images

    with open('../site/data/manifest.json', 'w', encoding = 'utf-8') as f:
        json.dump(data, f, indent=2)

build()