# 📊 ETL IBGE - Estimativas de População 2025

Este projeto consiste em um pipeline de **ETL (Extract, Transform, Load)** desenvolvido em Python para processar dados de estimativa populacional do IBGE. O script extrai dados de uma planilha Excel (.xls), realiza a limpeza e normalização dos dados e os armazena em um banco de dados relacional SQLite.

## 🚀 Tecnologias Utilizadas

* **Python 3.11**
* **Pandas**: Para manipulação e limpeza dos dados.
* **SQLite3**: Para armazenamento dos dados estruturados.
* **xlrd**: Para suporte à leitura de arquivos Excel (.xls).

## 📂 Estrutura do Projeto

```text
projeto-etl-ibge/
├── data/
│   └── raw/            # Planilhas originais baixadas do IBGE
├── database/           # Banco de dados SQLite (.db) gerado
├── scr/                # Scripts Python (Source Code)
│   ├── main.py         # Script principal de ETL
│   └── consulta.py     # Script para testes e consultas SQL
├── requirements.txt    # Dependências do projeto
└── README.md


🛠️ Como Executar
Instale as dependências:

Bash
pip install pandas xlrd
Execute o Pipeline de ETL:

Bash
python scr/main.py
Este comando lerá a planilha, limpará os cabeçalhos do IBGE e criará o banco de dados.

Consulte os dados:

Bash
python scr/consulta.py
🧹 Processo de Limpeza (Transformação)
A planilha original do IBGE possui um formato voltado para leitura humana (com títulos, notas de rodapé e células mescladas). O script realiza:

Remoção de cabeçalhos decorativos (skiprows).

Renomeação de colunas para padrão de banco de dados (Estado, Populacao).

Conversão de tipos (Transforma strings em inteiros para cálculos).

Filtragem de ruídos (Remove notas de rodapé e linhas nulas).

📝 Autor
Desenvolvido por Marcela Formiga — https://www.linkedin.com/in/marcelaformiga/