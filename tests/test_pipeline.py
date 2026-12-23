import requests

import scraper
from database import buscar_proxima_pagina, contar_total_de_livros, salvar_lote

CARD = """
<article class="product_pod">
  <h3><a href="livro_1/index.html" title="O Hobbit">O Hob...</a></h3>
  <p class="price_color">£51.77</p>
  <p class="instock availability"><i class="icon-ok"></i> {estoque} </p>
</article>"""
PROXIMA = '<li class="next"><a href="page-2.html">next</a></li>'
URL = "http://books.toscrape.com/catalogue/page-1.html"


def test_extrai_campos_do_livro():
    livros, tem_proxima = scraper.extrair_pagina(CARD.format(estoque="In stock") + PROXIMA, URL)
    assert livros == [{
        "url": "http://books.toscrape.com/catalogue/livro_1/index.html",
        "titulo": "O Hobbit",
        "preco": 51.77,
        "estoque": True,
    }]
    assert tem_proxima


def test_identifica_livro_sem_estoque():
    livros, _ = scraper.extrair_pagina(CARD.format(estoque="Out of stock"), URL)
    assert livros[0]["estoque"] is False


def test_erro_de_rede_nao_derruba_o_pipeline(monkeypatch):
    def falhar(*args, **kwargs):
        raise requests.ConnectionError("sem internet")
    monkeypatch.setattr(scraper.requests, "get", falhar)
    assert scraper.raspar_lote(pagina_inicial=3) == ([], 3)


def test_lote_para_na_falha_e_guarda_a_pagina(monkeypatch):
    html = CARD.format(estoque="In stock") + PROXIMA
    monkeypatch.setattr(scraper, "buscar_html", lambda url: None if "page-3" in url else html)
    livros, proxima = scraper.raspar_lote(pagina_inicial=1, quantidade=5)
    assert (len(livros), proxima) == (2, 3)


def test_volta_ao_inicio_no_fim_do_catalogo(monkeypatch):
    monkeypatch.setattr(scraper, "buscar_html", lambda url: CARD.format(estoque="In stock"))
    _, proxima = scraper.raspar_lote(pagina_inicial=50)
    assert proxima == 1


def test_nao_duplica_e_atualiza_preco(tmp_path):
    banco = str(tmp_path / "teste.db")
    livro = {"url": "u1", "titulo": "Harry Potter", "preco": 30.0, "estoque": True}

    assert buscar_proxima_pagina(banco) == 1
    assert salvar_lote([livro], 6, banco) == 1
    assert salvar_lote([{**livro, "preco": 25.0}], 11, banco) == 0

    assert contar_total_de_livros(banco) == 1
    assert buscar_proxima_pagina(banco) == 11
    from database import conectar
    conn = conectar(banco)
    assert conn.execute("SELECT preco FROM livros").fetchone()[0] == 25.0
    conn.close()
