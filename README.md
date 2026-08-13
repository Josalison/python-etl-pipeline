# 📚 Books to Scrape - Pipeline ETL Incremental

Este repositório contém uma solução completa de **Engenharia de Dados** que realiza a extração, armazenamento e geração de relatórios de dados de livros utilizando **Python, SQLite, Pandas e GitHub Actions**.

---

## 📌 Arquitetura e Recursos

* **Carga Incremental em Lotes (Batching):** O pipeline raspa 5 páginas (~100 livros) por dia para otimizar consumo de rede e recursos.
* **Modularização ETL:**
  * `extractor.py`: Raspagem de dados web com BeautifulSoup e tratamento de erros de rede.
  * `database.py`: Armazenamento em SQLite com chave única anti-duplicidade (`INSERT OR IGNORE`).
  * `reporter.py`: Processamento analítico com Pandas e exportação do catálogo em CSV.
  * `main.py`: Orquestrador responsável pelo fluxo fim a fim.
* **Automação CI/CD:** Agendamento diário automático via **GitHub Actions** configurado em cron.

---

## 🛠️ Tecnologias Utilizadas

* **Linguagem:** Python 3.11
* **Scraping:** BeautifulSoup4, Requests
* **Banco de Dados:** SQLite3
* **Análise de Dados:** Pandas
* **CI/CD & DevOps:** GitHub Actions

---

## 🚀 Como Executar Localmente

1. **Clone este repositório:**
   ```bash
   git clone [https://github.com/SEU_USUARIO/NOME_DO_REPOSITORIO.git](https://github.com/SEU_USUARIO/NOME_DO_REPOSITORIO.git)
   cd NOME_DO_REPOSITORIO
