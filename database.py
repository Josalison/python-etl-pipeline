import sqlite3

def salvar_banco_sqlite(dataset: list[dict], nome_banco: str = "estante.db"):
    conn=sqlite3.connect(nome_banco)
    cursor = conn.cursor()
    cursor.execute("""CREATE TABLE IF NOT EXISTS livros (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    titulo TEXT NOT NULL UNIQUE,
    preco TEXT NOT NULL,
    estoque BOOLEAN NOT NULL)"""
                )



    for livro in dataset:
        cursor.execute("""INSERT OR IGNORE INTO livros (titulo, preco, estoque)
        VALUES (?, ?, ?) """,
        (livro["titulo"], livro["preco"], livro["estoque"]))
    conn.commit()
    conn.close( )

    print(f"[BANCO DE DADOS] processamento concluido! {dataset} itens analisados em {nome_banco}" )

def contar_total_de_livros(nome_banco: str = "estante.db")->int:
    conn = sqlite3.connect(nome_banco)
    cursor = conn.cursor()

    cursor.execute("""CREATE TABLE IF NOT EXISTS livros (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    titulo TEXT NOT NULL UNIQUE,
    preco TEXT NOT NULL,
    estoque BOOLEAN NOT NULL)"""
                )
    
    cursor.execute("SELECT COUNT(*) FROM livros")
    total = cursor.fetchone()[0]
    conn.close()
    return total
    

if __name__ == "__main__":
    print("🧪 Testando a inteligência anti-duplicidade do Banco...")

    # Simulação 1: Primeira Carga de Dados
    carga_1 = [
        {"titulo": "O Senhor dos Anéis", "preco": "£50.00", "estoque": True},
        {"titulo": "Harry Potter", "preco": "£30.00", "estoque": True}
    ]
    salvar_banco_sqlite(carga_1)

    # Simulação 2: Rodou o scraping de novo!
    # O Harry Potter mudou de preço, O Senhor dos Anéis continua igual, e veio um Livro Novo.
    carga_2 = [
        {"titulo": "O Senhor dos Anéis", "preco": "£50.00", "estoque": True},  # Repetido
        {"titulo": "Harry Potter", "preco": "£25.00", "estoque": True},        # Repetido (mas mudou o preço!)
        {"titulo": "O Hobbit", "preco": "£40.00", "estoque": True}             # NOVO!
    ]
    salvar_banco_sqlite(carga_2)