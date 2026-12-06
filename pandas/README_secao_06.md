# 🐼 Seção 6 — Ordenar

Como colocar as linhas de uma tabela em ordem (crescente, decrescente, por mais de uma coluna), pegar só os maiores e os menores, e o que acontece com o índice depois de ordenar.

Dados usados: o `df` criado na Seção 5 (vendas com `preco`, `produto` e `valor_total`). A célula dos valores em branco usa a tabela `vendas` original.

---

## 📋 Comandos

| Comando | O que faz | O que devolve |
|---|---|---|
| `df.sort_values('valor_total')` | Ordena pela coluna, do menor para o maior (padrão) | DataFrame novo |
| `df.sort_values('valor_total', ascending=False)` | Ordena do maior para o menor | DataFrame novo |
| `df.sort_values(['cidade', 'valor_total'], ascending=[True, False])` | Ordena por duas colunas, cada uma com a sua direção | DataFrame novo |
| `df.nlargest(5, 'valor_total')` | Pega as 5 linhas com os maiores valores | DataFrame |
| `df.nsmallest(3, 'valor_total')` | Pega as 3 linhas com os menores valores | DataFrame |
| `top.reset_index(drop=True)` | Recomeça o índice em 0 e descarta o índice antigo | DataFrame novo |
| `na_position='first'` | Coloca os brancos (`NaN`) no começo (o padrão é o final) | Opção do `sort_values` |
| `.is_monotonic_decreasing` | Confere se a coluna está em ordem decrescente | `True` ou `False` |

---

## 💻 Código

```python
# 1. Crescente (o padrão) e decrescente
df.sort_values('valor_total').head()
df.sort_values('valor_total', ascending=False).head()

# 2. Por duas colunas: cidade de A a Z e, dentro de cada cidade, o maior valor primeiro
df.sort_values(['cidade', 'valor_total'], ascending=[True, False]).head(10)

# 3. Os maiores e os menores
df.nlargest(5, 'valor_total')
df.nsmallest(3, 'valor_total')

# 4. O que acontece com o índice
top = df.sort_values('valor_total', ascending=False)
top.head(3)    # o índice ficou fora de ordem
top.iloc[0]    # a primeira linha da tabela ordenada (por posição)
top.loc[0]     # a linha de rótulo 0 (a primeira da tabela original)

# 5. Arrumando o índice
top = top.reset_index(drop=True)
top.head(3)
print(top['valor_total'].is_monotonic_decreasing)   # True

# 6. Valores em branco
vendas.sort_values('cidade').tail()                      # os NaN vão para o final
vendas.sort_values('cidade', na_position='first').head() # ou para o começo
```

---

## ⚖️ `iloc[0]` x `loc[0]` ao ordenar

| | Tabela original | Depois do `sort_values` | Depois do `reset_index` |
|---|---|---|---|
| `iloc[0]` | venda 1 | venda 41 (a de maior valor) | venda 41 |
| `loc[0]` | venda 1 | venda 1 | venda 41 |

O índice **acompanha a linha** quando você ordena. Por isso o `loc[0]` continua apontando para a mesma venda de antes, e o `iloc[0]` aponta para a primeira linha da tabela nova. O `reset_index` faz os dois voltarem a coincidir.

---

## 🔎 O que observei nos dados

- O menor valor de venda é **80.0** e o maior é **17500.0**.
- Ordenando por `cidade` e `valor_total`, as primeiras linhas são de **Campinas**, com os maiores valores da cidade primeiro.
- A venda mais cara é a **41**: Bruno, Notebook, 5 unidades, `valor_total` de **17500.0**.
- Depois do `sort_values`, o índice do `top` começa fora de ordem (`[40, 99, 121]`), e o `iloc[0]` e o `loc[0]` trazem **vendas diferentes**.
- Depois do `reset_index`, o índice volta a ser `[0, 1, 2]` e os dois trazem a mesma venda.
- Na coluna `cidade` da `vendas` original, os `NaN` aparecem no final, ou no começo com `na_position='first'`.

---

## ⚠️ Pegadinhas

- O `sort_values` **não altera o `df`**: devolve uma tabela nova. Para guardar, atribua o resultado: `top = df.sort_values(...)`.
- O índice acompanha a linha ao ordenar. Para recomeçar em 0, use `reset_index(drop=True)`.
- Em `ascending=[True, False]` é preciso **uma opção por coluna**, na mesma ordem das colunas.
- Para ver só os maiores ou os menores, `nlargest` e `nsmallest` são mais curtos do que ordenar e usar o `head`.
- Num notebook, a **ordem em que as células rodam importa**. Se o `reset_index` rodar antes da comparação entre `iloc` e `loc`, o índice já estará em ordem e a diferença some.

---

➡️ **Próxima seção:** 7. Agrupar (`groupby`, `agg`)
