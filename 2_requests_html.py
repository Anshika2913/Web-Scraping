#use requests_html to scrape data from webpages that require javascript rendering
from requests_html import HTMLSession
session = HTMLSession()
r=session.get('https://python.org/')
# print(r.html.links)

about=r.html.find('.tier-2k',first=True)
print(about.text)
print(about.attrs)
