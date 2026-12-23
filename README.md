# 📚 Books to Scrape - Pipeline ETL Incremental

Pipeline em Python que coleta o catálogo do [Books to Scrape](http://books.toscrape.com/) (site feito para praticar raspagem), trata os dados, armazena em SQLite e gera um relatório em CSV. Roda todos os dias pelo GitHub Actions.

## 🎯 Problema que resolve

Acompanhar preço e estoque de um catálogo de 1.000 livros sem baixar tudo de uma vez e sem duplicar registros.

## ⚙️ Como funciona

| Etapa | Arquivo | O que faz |
|---|---|---|
| Extração | `scraper.py` | Lê 5 páginas por execução (cerca de 100 livros) com Requests e BeautifulSoup |
| Transformação | `scraper.py` | Converte o preço para número e o estoque para verdadeiro/falso |
| Carga | `database.py` | Insere livros novos e atualiza os existentes, usando a URL como chave única |
| Relatório | `reporter.py` | Calcula os totais com Pandas e exporta o CSV |
| Orquestração | `main.py` | Executa as etapas em ordem |

**Carga incremental:** o banco guarda a próxima página. Em 10 execuções o catálogo fica completo; depois, o pipeline recomeça da página 1 para atualizar preços e estoque.

**Falha de rede:** o que já foi coletado é salvo, e a execução seguinte recomeça na página que falhou.

## 🛠️ Tecnologias

Python, Requests, BeautifulSoup, SQLite, Pandas, Pytest e GitHub Actions.

## 🚀 Como executar

```bash
git clone https://github.com/Josalison/python-etl-pipeline.git
cd python-etl-pipeline
pip install -r requirements.txt
python main.py
```

Para rodar os testes:

```bash
pytest
```

## 🤖 Automação

A cada push, o GitHub Actions roda os testes. Todo dia, às 8h (horário de Brasília), ele roda os testes e a coleta. O CSV fica disponível na página da execução, em **Artifacts**.

O banco é mantido entre execuções pelo cache do GitHub. Se o cache expirar, a coleta recomeça da página 1.
