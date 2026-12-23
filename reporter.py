from contextlib import closing

import pandas as pd

from database import conectar

def gerar_relatorio(nome_banco: str = "estante.db", nome_relatorio: str = "relatorio_livros.csv") -> pd.DataFrame:
    with closing(conectar(nome_banco)) as conn:
        df = pd.read_sql_query("SELECT * FROM livros ORDER BY titulo", conn)

    df["estoque"] = df["estoque"].astype(bool)
    df.to_csv(nome_relatorio, index=False, encoding="utf-8-sig")

    print("\n📊 --- RELATÓRIO DE LIVROS ---")
    print(f"Total de registros: {len(df)}")
    print(f"Livros em estoque: {df['estoque'].sum()}")
    print(f"Preço médio: £{df['preco'].mean():.2f}")
    print(f"Relatório salvo em: {nome_relatorio}")
    return df

if __name__ == "__main__":
    gerar_relatorio()
