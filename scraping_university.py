# LuisOR
import requests
from bs4 import BeautifulSoup
from tabulate import tabulate

WEBURL = "https://www.universidadperu.com/universidades-peru.php"
HEADERS = ['Nombre', 'Departamento', 'Distrito', 'Dirección', 'Teléfono', 'Web', 'Email', 'Tipo', 'Categoría', 'URL']
# https://www.universidadperu.com/universidad-nacional-del-callao.php

HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)"
                  "AppleWebKit/537.36 (KHTML, like Gecko)"
                  "Chrome/120.0.0.0 Safari/537.36"
}

def clear():
    print("\033c", end="")

def get_page(url=WEBURL, headers=HEADERS):
    return requests.get(url, headers=headers)

def parser_page(content):
    return BeautifulSoup(content, "html.parser")

def search_page(url):
    collection = []
    response = get_page(url=url)
    if response.status_code == 200:
        parser = parser_page(response.content)
        data = parser.find('main', id='main-content').find_all('p')
        # print(data[0].text)
        for item in data:

            try:

                if item.contents[1].strip() == '':
                    collection.append(str(item.find('a').text).strip())
                    # print(str(item.find('a').text).strip())
                else:
                    collection.append(item.contents[1].strip())
                    # print(item.contents[1].strip())

            except Exception as ex:
                collection.append('')
        
        return collection
    else:
        return ['','','','','','','','']

def run():

    response = get_page()

    if response.status_code == 200:
        data = (parser_page(response.content)).find('main', id="main-content").find_all('a')
        colection = []
        porcent = len(data)
        for item in data:
            print(item.text)
            colection.append([item.text] + search_page(f'https://www.universidadperu.com/{item['href']}') + [f'https://www.universidadperu.com/{item['href']}'])

        print(tabulate(colection, headers=HEADERS, tablefmt='grid'))
    else:
        print("""Something went wrong""")

if __name__ == "__main__":
    run()
      