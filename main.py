import requests
import bs4

KEY_WORDS = ['сервер', 'облако', 'файл', 'анализ']
domein = 'https://habr.com'
url ='https://habr.com/ru/articles/'
response = requests.get(url)
soup = bs4.BeautifulSoup(response.text, features ='lxml')


articles = soup.select_one('div.tm-articles-list')

articles_list = articles.select('div.tm-article-snippet.tm-article-snippet')

for article in articles_list:
  title = article.select_one('h2.tm-title.tm-title_h2').text.strip()
  text = article.select_one('div.tm-article-body.tm-article-snippet__lead').text.strip()
  for word in KEY_WORDS:
    if word in title or word in text:
      date = article.select_one('time')['title']
      link = domein + article.select_one('a.tm-title__link')['href']
      print(f'<{date}> - <{title}> - <{link}>')
      break
  

  
  
