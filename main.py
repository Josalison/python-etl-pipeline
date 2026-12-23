import sys

from database import buscar_proxima_pagina, salvar_lote
from reporter import gerar_relatorio
from scraper import raspar_lote

PAGINAS_POR_EXECUCAO = 5

def executar_pipeline_completo() -> None:
    # o terminal do Windows pode não aceitar emojis
    sys.stdout.reconfigure(encoding="utf-8")

    pagina_inicial = buscar_proxima_pagina()
    livros, proxima_pagina = raspar_lote(pagina_inicial, PAGINAS_POR_EXECUCAO)
    if not livros:
        # código de saída 1 faz a execução aparecer como falha no GitHub Actions
        sys.exit("[ERRO] Nenhum dado extraído do site!")

    salvar_lote(livros, proxima_pagina)
    gerar_relatorio()

if __name__ == "__main__":
    executar_pipeline_completo()
