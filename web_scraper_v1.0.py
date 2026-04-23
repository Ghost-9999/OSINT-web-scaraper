import requests as rq
from bs4 import BeautifulSoup as bs

url = input("Enter link: ")
r = rq.get(url)
soup = bs(r.text, 'html.parser')

anchor = soup.find_all('a')
for a in anchor:
    print(a.get('href'))