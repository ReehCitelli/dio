# Roadmap do projeto pandas

**Progresso:** 1 de 11 seções concluídas (9,1%)

Para atualizar, troque `[ ]` por `[x]` quando terminar uma seção.

## Seções

- [x] **1. Ler e explorar os dados:** `read_csv`, `head`, `tail`, `shape`, `info`, `describe`, `value_counts`
- [ ] **2. Selecionar colunas e linhas:** `loc`, `iloc`
- [ ] **3. Filtrar:** condições, `isin`, `query`
- [ ] **4. Valores faltantes:** `isna`, `fillna`, `dropna`
- [ ] **5. Criar e transformar colunas:** operações, `map`, `apply`
- [ ] **6. Ordenar:** `sort_values`
- [ ] **7. Agrupar:** `groupby`, `agg`
- [ ] **8. Juntar tabelas:** `merge`, `concat`
- [ ] **9. Datas:** `to_datetime`, `.dt`
- [ ] **10. Tabela dinâmica:** `pivot_table`
- [ ] **11. Gráfico e exportar:** `plot`, `to_csv`

## Preparação (fora do notebook)

| O que | Pra quê |
|---|---|
| `python -m venv .venv` | Cria um ambiente virtual só do projeto |
| `pip install pandas matplotlib ipykernel` | Instala as bibliotecas dentro do ambiente virtual |
| `gerar_dados.py` (`open`, `write`, `random`) | Cria os dois arquivos `.csv` de exemplo (produtos e vendas) |
| `.gitignore` | Evita subir `.venv/` e `__pycache__/` para o GitHub |
| Select Kernel → `.venv` | Faz o notebook usar o ambiente com as bibliotecas instaladas |

## Comandos usados

| Seção | Comando | O que faz |
|---|---|---|
| 1 | `import pandas as pd` | Carrega a biblioteca (`pd` é o apelido padrão) |
| 1 | `pd.read_csv('arquivo.csv')` | Lê um CSV e cria um DataFrame (a tabela) |
| 1 | `.head(n)` | Mostra as primeiras `n` linhas (padrão: 5) |
| 1 | `.tail(n)` | Mostra as últimas `n` linhas |
| 1 | `.shape` | Tamanho da tabela: `(linhas, colunas)` |
| 1 | `.info()` | Colunas, tipos e quantos valores não estão em branco |
| 1 | `.describe()` | Média, mínimo, máximo etc. das colunas numéricas |
| 1 | `['coluna'].value_counts()` | Conta quantas vezes cada valor aparece |

## Conceitos que apareceram

- **DataFrame:** a tabela inteira. Uma coluna sozinha (`vendas['cliente']`) é uma **Series**.
- **`.shape` (sem parênteses):** é uma informação da tabela. Já `.head()` e `.info()` têm parênteses porque são ações.
- **NaN:** como o pandas mostra um valor em branco.

## O que foi descoberto nos dados

| Descoberta | Valor | % das vendas | Tratada na seção |
|---|---|---|---|
| Total de vendas (linhas) | 200 | | |
| Colunas na tabela de vendas | 7 | | |
| Valores em branco em `cidade` | 14 | 7,0% | 4 |
| Valores em branco em `pagamento` | 11 | 5,5% | 4 |
| Coluna `data` lida como texto (`str`) | | | 9 |
| Cliente com mais vendas: Gabi | 30 | 15,0% | |

*Fonte: saídas de `.shape`, `.info()` e `.value_counts()` no notebook (Seção 1, arquivo `dados/vendas.csv` gerado por `gerar_dados.py`).*
