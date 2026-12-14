from bs4 import BeautifulSoup
from wiki_client import get_article

def parse(html):
    soup = BeautifulSoup(html.content, 'html.parser')
    article_title = soup.find(class_='mw-page-title-main').get_text()
    article_url = f'https://en.wikipedia.org/wiki/{article_title}'
    items = soup.find_all(typeof='mw:File/Thumb')

    results = []
    for e in items:
        hyperlink = e.find('a')
        image_url = hyperlink.get('href')
        caption = e.get_text()

        element = {}
        element['image_url'] = image_url
        element['caption'] = caption
        element['article_title'] = article_title
        element['article_url'] = article_url
        results.append(element)

    return results