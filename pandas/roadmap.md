# Roadmap do projeto pandas

**Progresso:** 7 de 11 seções concluídas (63,6%)

Para atualizar, troque `[ ]` por `[x]` quando terminar uma seção.

## Seções

- [x] **1. Ler e explorar os dados:** `read_csv`, `head`, `tail`, `shape`, `info`, `describe`, `value_counts`
- [x] **2. Selecionar colunas e linhas:** `loc`, `iloc`
- [x] **3. Filtrar:** condições, `isin`, `query`
- [x] **4. Valores faltantes:** `isna`, `fillna`, `dropna`
- [x] **5. Criar e transformar colunas:** operações, `map`, `apply`
- [x] **6. Ordenar:** `sort_values`
- [x] **7. Agrupar:** `groupby`, `agg`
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
| 2 | `df['coluna']` | Seleciona uma coluna (Series) |
| 2 | `df[['col1', 'col2']]` | Seleciona várias colunas (DataFrame) |
| 2 | `.iloc[0:3]` | Seleciona linhas por posição (o último não entra) |
| 2 | `.loc[0:3]` | Seleciona linhas por rótulo (o último entra) |
| 2 | `.set_index('coluna')` | Usa uma coluna como rótulo das linhas |
| 3 | `df[df['col'] > 3]` | Filtra as linhas que atendem à condição |
| 3 | `(cond1) & (cond2)` e `(cond1) \| (cond2)` | Combina condições: E e OU |
| 3 | `.isin([...])` | Filtra por vários valores possíveis |
| 3 | `.query("texto")` | Escreve o filtro como texto |
| 4 | `.isna()` e `.notna()` | Marca os valores em branco e os preenchidos |
| 4 | `.value_counts(dropna=False)` | Conta os valores incluindo os `NaN` |
| 4 | `.dropna()` | Descarta as linhas com branco |
| 4 | `.fillna(valor)` | Preenche os brancos com um valor |
| 5 | `.map(...)` | Procura valores numa Series ou troca usando um dicionário |
| 5 | `.apply(funcao)` | Roda uma função sua em cada valor da coluna |
| 5 | `.str.upper()` | Aplica funções de texto na coluna inteira |
| 5 | `.rename(columns={...})` e `.drop(columns=[...])` | Renomeia e remove colunas (devolvem tabela nova) |
| 5 | `.copy()` | Faz uma cópia independente da tabela |
| 6 | `.sort_values('coluna')` | Ordena pela coluna (crescente é o padrão; `ascending=False` inverte) |
| 6 | `.sort_values(['a', 'b'], ascending=[True, False])` | Ordena por duas colunas, cada uma com a sua direção |
| 6 | `.nlargest(n, 'coluna')` e `.nsmallest(n, 'coluna')` | Pegam as `n` maiores e as `n` menores linhas |
| 6 | `.reset_index(drop=True)` | Recomeça o índice em 0 e descarta o índice antigo |
| 7 | `.groupby('coluna')['valor'].sum()` | Soma a coluna em cada grupo (também `mean` e `size`) |
| 7 | `.agg(['sum', 'mean', 'count'])` | Faz várias contas de uma vez |
| 7 | `.agg(nome=('coluna', 'conta'))` | Várias contas, com nomes nas colunas do resultado |
| 7 | `.groupby(['a', 'b'])` | Agrupa por duas colunas (uma lista dentro do `groupby`) |
| 7 | `.reset_index()` e `as_index=False` | Transformam o resultado do `groupby` em tabela comum |
| 7 | `.round(2)` | Arredonda o resultado (fica fora do `agg`) |
| 7 | `dropna=False` | Inclui o grupo dos valores em branco no `groupby` |

## Conceitos que apareceram

- **DataFrame:** a tabela inteira. Uma coluna sozinha (`vendas['cliente']`) é uma **Series**.
- **`.shape` (sem parênteses):** é uma informação da tabela. Já `.head()` e `.info()` têm parênteses porque são ações.
- **NaN:** como o pandas mostra um valor em branco.
- **`loc` x `iloc`:** `loc` busca pelo **rótulo** e inclui o último valor do intervalo. `iloc` busca pela **posição** e não inclui o último.
- **Máscara:** uma condição que dá `True` ou `False` para cada linha. O filtro mantém só as linhas `True`.
- **Tabela nova:** `dropna`, `fillna`, `rename` e `drop` não alteram o original. Para guardar o resultado, atribua a uma variável.
- **`map` com dicionário:** o que não está no dicionário vira `NaN`.
- **Índice ao ordenar:** o índice acompanha a linha. Depois do `sort_values`, `loc[0]` e `iloc[0]` trazem vendas diferentes, e o `reset_index(drop=True)` faz os dois voltarem a coincidir.
- **Groupby:** separa as linhas em grupos, calcula em cada um e junta o resultado numa tabela, com o nome do grupo no índice. Ele **ignora os brancos** da coluna de agrupamento, a menos que use `dropna=False`.

## O que foi descoberto nos dados

| Descoberta | Valor | % das vendas | Seção relacionada |
|---|---|---|---|
| Total de vendas (linhas) | 200 | | |
| Colunas na tabela de vendas | 7 | | |
| Valores em branco em `cidade` | 14 | 7,0% | 4 |
| Valores em branco em `pagamento` | 11 | 5,5% | 4 |
| Linhas que sobram com `dropna()` | 175 | 87,5% | 4 |
| Coluna `data` lida como texto (`str`) | | | 9 |
| Cliente com mais vendas: Gabi | 30 | 15,0% | 1 |
| Vendas de faixa de valor **Alta** | 57 | 28,5% | 5 |
| Vendas de faixa de valor **Média** | 81 | 40,5% | 5 |
| Vendas de faixa de valor **Baixa** | 62 | 31,0% | 5 |
| Maior venda: venda 41 (Bruno, Notebook, 5 unidades) | R$ 17.500,00 | | 6 |
| Menor venda | R$ 80,00 | | 6 |
| Faturamento total | R$ 403.040,00 | | 7 |
| Cidade que mais vendeu: Sorocaba | R$ 101.830,00 | | 7 |
| Produto que mais faturou: Notebook | R$ 140.000,00 | | 7 |
| Linhas que o `groupby('cidade')` conta sem `dropna=False` | 186 | 93,0% | 7 |

*Fonte: saídas do notebook (Seções 1, 4, 5, 6 e 7), com o arquivo `dados/vendas.csv` gerado por `gerar_dados.py`.*
