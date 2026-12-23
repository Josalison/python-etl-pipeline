#bibliotecas
import re
from urllib.parse import urljoin

import requests
from bs4 import BeautifulSoup

URL_PAGINA = "http://books.toscrape.com/catalogue/page-{}.html"

#função de busca
def buscar_html(url: str) -> str | None:
    headers = {
        "user-agent": ("Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
        "AppleWebKit/537.36 (KHTML, like Gecko) "
        "Chrome/140.0.0.0 Safari/537.36")
    }
    try:
        response = requests.get(url, headers=headers, timeout=10)
        response.raise_for_status()
        # o site não informa a codificação; sem isso o preço vem como "Â£51.77"
        response.encoding = "utf-8"
        return response.text
    except requests.RequestException as e:
        print(f"[ERRO DE REDE] Falha ao acessar {url}: {e}")
        return None

#função de limpeza: "£51.77" -> 51.77
def converter_preco(texto: str) -> float | None:
    numero = re.search(r"\d+(?:\.\d+)?", texto)
    return float(numero.group()) if numero else None

#função de extração
def extrair_dados_livros(card, url_pagina: str) -> dict:
    link = card.find("h3").find("a")
    preco = card.find("p", class_="price_color")
    estoque = card.find("p", class_="availability")

    return {
        "url": urljoin(url_pagina, link["href"]),
        "titulo": link["title"],
        "preco": converter_preco(preco.text) if preco else None,
        "estoque": "in stock" in estoque.text.lower() if estoque else False,
    }

#função de raspagem de uma página
def extrair_pagina(html: str, url_pagina: str) -> tuple[list[dict], bool]:
    """Devolve os livros da página e se existe uma próxima página."""
    soup = BeautifulSoup(html, "html.parser")
    cards = soup.find_all("article", class_="product_pod")
    livros = [extrair_dados_livros(card, url_pagina) for card in cards]
    tem_proxima = soup.select_one("li.next") is not None
    return livros, tem_proxima

#função de raspagem de um lote de páginas
def raspar_lote(pagina_inicial: int, quantidade: int = 5) -> tuple[list[dict], int]:
    """Raspa até `quantidade` páginas e devolve os livros e a página da próxima execução."""
    dataset = []
    pagina = pagina_inicial

    for _ in range(quantidade):
        url = URL_PAGINA.format(pagina)
        html = buscar_html(url)
        if not html:
            break  # a próxima execução tenta de novo a partir desta página

        livros, tem_proxima = extrair_pagina(html, url)
        dataset.extend(livros)
        print(f"[EXTRAÇÃO] Página {pagina}: {len(livros)} livros")

        if not tem_proxima:
            pagina = 1  # fim do catálogo: recomeça para atualizar preços e estoque
            break
        pagina += 1

    return dataset, pagina

#main
if __name__ == "__main__":
    livros, proxima = raspar_lote(pagina_inicial=1, quantidade=1)
    print(f"{len(livros)} livros extraídos. Próxima página: {proxima}")
    for livro in livros[:5]:
        print(livro)
