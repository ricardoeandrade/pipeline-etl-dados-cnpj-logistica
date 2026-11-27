# Pipeline ETL, Limpeza de Dados Cadastrais (CNPJ) e Análise em Lotes

Projeto prático de Engenharia e Análise de Dados desenvolvido em **Python (Pandas)** para higienização de bases sujas, processamento de grandes volumes em lotes (`chunksize`), enriquecimento cadastral via API REST e persistência em banco de dados SQL.

## Problema de Negócio
Bases comerciais e cadastrais frequentemente apresentam inconsistências como perda de zeros à esquerda em CNPJs, datas inválidas, registros duplicados e grande volume de linhas que inviabilizam o tratamento manual em planilhas.

## Solução Desenvolvida
1. **Processamento Escalável (`chunksize`):** Leitura e filtragem de base com 100.000 registros em blocos de 25.000 linhas para otimização de memória RAM.
2. **Higienização e Padronização:** Limpeza de caracteres especiais via Expressões Regulares (`regex`), recomposição de 14 dígitos (`zfill`) e conversão segura de datas (`pd.to_datetime` com `errors='coerce'`).
3. **Enriquecimento via API REST:** Consumo automatizado de dados públicos de CNPJ (`requests`) com controle de requisições (`time.sleep`) e tratamento de exceções (`try/except`).
4. **Modelagem e Entrega Executiva:** Cruzamento relacional (`LEFT JOIN` via `merge`), tratamento de valores ausentes (`fillna`), gravação em banco **SQLite** e geração de relatórios gerenciais multi-abas em Excel (`openpyxl`).

## Tecnologias Utilizadas
* **Linguagem:** Python 3
* **Bibliotecas:** Pandas, NumPy, Requests, SQLite3, Pathlib, OpenPyXL
* **Ferramentas Complementares:** SQL, Excel Avançado e Power Query

