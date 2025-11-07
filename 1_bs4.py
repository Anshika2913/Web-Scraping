#use beautifulsoup to parse html content
from bs4 import BeautifulSoup

with open("amazon_earphones.html","r",encoding='utf-8') as f:
    html=f.read()

soup=BeautifulSoup(html,'html.parser')
# print(soup.prettify())
print(soup.title.text)