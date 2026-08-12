#bibliotecas
import time
import requests
from bs4 import BeautifulSoup

#funcão de busca
def buscar_html(url:str)->str|None:
    headers = {
        "user-agent": ("Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
        "AppleWebKit/537.36"
        " (KHTML, like Gecko) "
        "Chrome/237.84.2.178 Safari/537.36")
    }
    try:
        response = requests.get(url, headers=headers, timeout=10)
        response.raise_for_status()
        return response.text
    except requests.RequestsException as e:
        print(f"[ERRO DE REDE] Falha ao acessar {url}: {e}")
        return None

#função de extração
def extrair_dados_livros(cards_html) -> dict:
    titulo_elemento = cards_html.find("h3").find("a")
    titulo = titulo_elemento["title"] if titulo_elemento else "N/A"

    preco_elemento = cards_html.find("p", class_="price_color")
    preco = preco_elemento.text.strip() if preco_elemento else "N/A"
    estoque_elemen = cards_html.find("p", class_="instock availability")
    estoque = "instock" in estoque_elemen.text if estoque_elemen else False

    return {
        "titulo": titulo,
        "preco": preco,
        "estoque": estoque
    }

#função de raspagem
def raspar_site_html(url_base: str)->list[dict]:
    html = buscar_html(url_base)
    if not html:
        return []
    soup = BeautifulSoup(html, "html.parser")
    cards_livros = soup.find_all("article", class_="product_pod")
    dataset = []
    for cards in cards_livros:
        dados = extrair_dados_livros(cards)
        dataset.append(dados)
    return dataset

#main
if __name__ == "__main__":
    URL_ALVO = "http://books.toscrape.com/"
    print("[START] Iniciando pipeline de scraping...")
    resultado = raspar_site_html(URL_ALVO)
    print(f"\n✅ Concluído! {len(resultado)} itens extraídos com sucesso:\n")
    for item in resultado[:5]:
        print(item)
    