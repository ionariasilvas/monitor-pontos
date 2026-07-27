import requests
from bs4 import BeautifulSoup

urls = {
    "Esfera": "https://www.esfera.com.vc/junte-pontos/junte-pontos/esf02163",
    "Livelo": "https://www.livelo.com.br/juntar-pontos/todos-os-parceiros"
}

for nome, url in urls.items():

    html = requests.get(
        url,
        headers={
            "User-Agent":"Mozilla/5.0"
        }
    )

    texto = BeautifulSoup(html.text, "html.parser").get_text(" ", strip=True)

    if "Magalu" in texto and "10" in texto:
        print(f"PROMOÇÃO ENCONTRADA! {nome}")
