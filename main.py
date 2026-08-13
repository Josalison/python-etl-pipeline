from scraper import raspar_site_html
from database import salvar_banco_sqlite
from reporter import gerar_relatorio

def executar_pipelines_completo()-> None:

    URL_ALVO = "http://books.toscrape.com/"
    dados = raspar_site_html(URL_ALVO)
    if not dados:
        print("[ERRO] Nenhum dado extraído do site!")
        return
    salvar_banco_sqlite(dados)
    gerar_relatorio()

if __name__ == "__main__":
    executar_pipelines_completo()
    

