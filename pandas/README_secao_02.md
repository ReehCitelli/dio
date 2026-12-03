# 🐼 Seção 2 — Selecionar colunas e linhas

Como pegar apenas uma parte de um DataFrame: uma coluna, várias colunas, linhas específicas ou um pedaço da tabela (linhas e colunas juntas).

Dados usados: `dados/vendas.csv` (200 vendas, 7 colunas), lido na Seção 1 como `vendas`.

---

## 📋 Comandos

| Comando | O que faz | O que devolve |
|---|---|---|
| `vendas['cliente']` | Seleciona uma coluna | Series |
| `vendas[['cliente', 'cidade']]` | Seleciona várias colunas (lista dentro dos colchetes) | DataFrame |
| `vendas.iloc[0]` | Seleciona uma linha pela **posição** | Series |
| `vendas.iloc[0:3]` | Seleciona linhas 0, 1 e 2 (o último **não** entra) | DataFrame |
| `vendas.loc[0:3]` | Seleciona linhas de rótulo 0, 1, 2 e 3 (o último **entra**) | DataFrame |
| `vendas.loc[0:2, ['cliente', 'cidade']]` | Linhas por rótulo e colunas por nome | DataFrame |
| `vendas.iloc[0:3, 4:6]` | Linhas e colunas, as duas por posição | DataFrame |
| `vendas.set_index('id_venda')` | Usa uma coluna como rótulo das linhas | DataFrame |

---

## 💻 Código

```python
vendas['cliente']                       # uma coluna vira uma Series
vendas[['cliente', 'cidade']]           # colchetes duplos: uma lista de colunas

vendas.iloc[0]                          # a primeira linha
vendas.iloc[0:3]                        # linhas 0, 1 e 2
vendas.loc[0:3]                         # linhas 0, 1, 2 e 3

vendas.loc[0:2, ['cliente', 'cidade']]  # linhas por rótulo, colunas por nome
vendas.iloc[0:3, 4:6]                   # linhas e colunas por posição

v2 = vendas.set_index('id_venda')       # id_venda passa a ser o rótulo das linhas
v2.loc[10]                              # a venda de id 10 (busca pelo rótulo)
v2.iloc[10]                             # a 11ª linha (busca pela posição)
```

---

## ⚖️ `loc` x `iloc`

| | `loc` | `iloc` |
|---|---|---|
| Busca por | **Rótulo** (o nome da linha) | **Posição** (número inteiro) |
| Último valor do intervalo | **Entra** (`0:3` traz 4 linhas) | **Não entra** (`0:3` traz 3 linhas) |
| Colunas | Pelo **nome** | Pela **posição** |
| Para lembrar | **l** de *label* | **i** de *integer* |

Na tabela original os rótulos são 0, 1, 2... e coincidem com as posições, por isso `loc` e `iloc` parecem iguais. Depois do `set_index('id_venda')` eles se separam.

---

## 🔎 O que observei nos dados

- `vendas['cliente']` é uma **Series** com 200 valores, e `vendas[['cliente', 'cidade']]` é um **DataFrame** com 200 linhas e 2 colunas.
- `vendas.iloc[0:3]` trouxe **3** linhas e `vendas.loc[0:3]` trouxe **4**.
- Com `id_venda` como rótulo, `v2.loc[10]` trouxe a venda de id **10**, e `v2.iloc[10]` trouxe a de id **11**, porque o `id_venda` começa em 1 e a posição 10 é a 11ª linha.

---

## ⚠️ Pegadinhas

- Para várias colunas, são **dois pares de colchetes**: um do acesso e outro da lista.
- O fim do intervalo funciona diferente: `iloc` é como o `range` (não inclui), `loc` inclui.
- Não confundir **posição** com **rótulo**: eles só coincidem enquanto o índice é o padrão (0, 1, 2...).

---

➡️ **Próxima seção:** 3. Filtrar (condições, `isin`, `query`)
