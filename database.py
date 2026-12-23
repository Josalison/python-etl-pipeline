import sqlite3
from contextlib import closing

def conectar(nome_banco: str = "estante.db") -> sqlite3.Connection:
    conn = sqlite3.connect(nome_banco)
    conn.execute("""CREATE TABLE IF NOT EXISTS livros (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        url TEXT NOT NULL UNIQUE,
        titulo TEXT NOT NULL,
        preco REAL,
        estoque BOOLEAN NOT NULL,
        atualizado_em TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP)"""
    )
    # guarda em qual página a próxima execução deve começar
    conn.execute("""CREATE TABLE IF NOT EXISTS controle (
        id INTEGER PRIMARY KEY CHECK (id = 1),
        proxima_pagina INTEGER NOT NULL)"""
    )
    return conn

def buscar_proxima_pagina(nome_banco: str = "estante.db") -> int:
    with closing(conectar(nome_banco)) as conn:
        linha = conn.execute("SELECT proxima_pagina FROM controle").fetchone()
    return linha[0] if linha else 1

def contar_total_de_livros(nome_banco: str = "estante.db") -> int:
    with closing(conectar(nome_banco)) as conn:
        return conn.execute("SELECT COUNT(*) FROM livros").fetchone()[0]

def salvar_lote(dataset: list[dict], proxima_pagina: int, nome_banco: str = "estante.db") -> int:
    """Insere livros novos, atualiza os existentes e devolve quantos eram novos."""
    antes = contar_total_de_livros(nome_banco)

    # "with conn" grava tudo junto: se algo falhar, nem os livros nem o progresso são salvos
    with closing(conectar(nome_banco)) as conn, conn:
        conn.executemany("""
            INSERT INTO livros (url, titulo, preco, estoque)
            VALUES (:url, :titulo, :preco, :estoque)
            ON CONFLICT(url) DO UPDATE SET
                titulo = excluded.titulo,
                preco = excluded.preco,
                estoque = excluded.estoque,
                atualizado_em = CURRENT_TIMESTAMP""",
            dataset)
        conn.execute("""
            INSERT INTO controle (id, proxima_pagina) VALUES (1, ?)
            ON CONFLICT(id) DO UPDATE SET proxima_pagina = excluded.proxima_pagina""",
            (proxima_pagina,))

    novos = contar_total_de_livros(nome_banco) - antes
    print(f"[BANCO DE DADOS] {len(dataset)} livros processados, {novos} novos em {nome_banco}")
    return novos
