import requests
import time
from fake_useragent import UserAgent

url="https://www.amazon.in/s?k=earphones&crid=29K27V0W60PNE&sprefix=earphones%2Caps%2C231&ref=nb_sb_noss_2"

session=requests.Session()
headers={"User-Agent":UserAgent().random,
         "Accept-Language":"en-US,en;q=0.9",
         "Accept-Encoding":"gzip, deflate, br",
         "Connection":"keep-alive",
         "Referer":"https://www.google.com/"
        }
time.sleep(2)
r=session.get(url)
# print(r.text)

with open("amazon_earphones.html","w",encoding='utf-8') as f:
    f.write(r.text)