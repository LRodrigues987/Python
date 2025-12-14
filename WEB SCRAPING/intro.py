import requests
from bs4 import BeautifulSoup
import json

url = "https://quotes.toscrape.com/"
response = requests.get(url)

html_bruto = response.text
soup = BeautifulSoup(html_bruto, "html.parser")

quotes = soup.find_all("div", class_= 'quote')

coleta = []

for quote in quotes:
    quote_text = quote.find('span', class_='text').text.strip()
    quote_text = quote_text.replace('"','').replace('"','')

    quote_author = quote.find('small', class_="author").text.strip()

    coleta.append(
        {"Citacao": quote_text,
         "Autor": quote_author}
                  )

print( json.dumps(coleta, indent = 4, ensure_ascii = "False"))

