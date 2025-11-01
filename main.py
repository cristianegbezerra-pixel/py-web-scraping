print("hello world!")
response = requests.get('https://quotes.toscrape.com')
#print(response.text) #para rodar o arquivo no vs cod py main.py
from bs4 import BeautifulSoup
soup = BeautifulSoup(response.text, 'html.parser')
frases = soup.find_all("span",class_="text")
for frase in frases:
    print(frase.text)