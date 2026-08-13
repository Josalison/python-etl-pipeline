import sqlite3
import pandas as pd

def gerar_relatorio(nome_do_banco: str = "estante.db"):
    conn = sqlite3.connect(nome_do_banco)
    query = "SELECT * FROM livros"
    df = pd.read_sql_query(query, conn)
    conn.close()

    total_registro = len(df)
    total_estoque = df["estoque"].sum()

    nome_do_relatorio = "relatorio_livro.csv"

    df.to_csv(nome_do_relatorio, index=False, encoding="utf-8")

    print("\n📊 --- RELATÓRIO DO ENGENHEIRO DE DADOS (PANDAS) ---")
    print(f"total de registros: {total_registro}")
    print(f"total de livros em estoque: {total_estoque}")
    print(df)
    print(f"relatório salvo em: {nome_do_relatorio} com sucesso!")

if __name__ == "__main__":
    print("🧪 Testando o módulo de relatório do Pandas...")
    gerar_relatorio()