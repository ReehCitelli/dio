# 🐼 Seção 7 — Agrupar

Como juntar as linhas por uma característica (cidade, produto, categoria) e calcular algo em cada grupo: total, média, contagem.

Dados usados: o `df` criado na Seção 5 (vendas com `preco`, `produto`, `valor_total` e `pagamento_tipo`), mais a coluna `categoria`, criada nesta seção. A última célula usa a tabela `vendas` original.

---

## 🧠 Como o `groupby` funciona

| Passo | O que acontece |
|---|---|
| 1. Separar | As linhas são divididas em grupos (uma cidade, um produto...) |
| 2. Calcular | Uma conta é feita em cada grupo (`sum`, `mean`, `count`...) |
| 3. Juntar | Os resultados voltam numa tabela, com o nome do grupo no índice |

---

## 📋 Comandos

| Comando | O que faz | O que devolve |
|---|---|---|
| `df.groupby('cidade')['valor_total'].sum()` | Soma a coluna em cada grupo | Series |
| `df.groupby('cidade').size()` | Conta quantas linhas tem cada grupo | Series |
| `df.groupby('cidade')['valor_total'].mean()` | Média da coluna em cada grupo | Series |
| `.agg(['sum', 'mean', 'count'])` | Faz várias contas de uma vez | DataFrame |
| `.agg(total=('valor_total', 'sum'))` | Várias contas, com nomes nas colunas do resultado (`nome=('coluna', 'conta')`) | DataFrame |
| `df.groupby(['categoria', 'pagamento_tipo'])` | Agrupa por duas colunas (uma lista dentro do `groupby`) | Grupos |
| `.reset_index()` | Transforma o resultado em tabela comum | DataFrame |
| `as_index=False` | Já devolve o grupo como coluna, com índice 0, 1, 2... | Opção do `groupby` |
| `.round(2)` | Arredonda o resultado (fica **fora** do `agg`) | Series ou DataFrame |
| `dropna=False` | Inclui o grupo dos valores em branco | Opção do `groupby` |

---

## 💻 Código

```python
# 0. Uma coluna a mais para agrupar
df['categoria'] = df['id_produto'].map(produtos.set_index('id_produto')['categoria'])

# 1. Somar por grupo
df.groupby('cidade')['valor_total'].sum()

# 2. Contar e tirar a média
df.groupby('cidade').size()
df.groupby('cidade')['valor_total'].mean().round(2)

# 3. Agrupar e ordenar
df.groupby('produto')['valor_total'].sum().sort_values(ascending=False)

# 4. agg com várias contas
df.groupby('categoria')['valor_total'].agg(['sum', 'mean', 'count']).round(2)

# 5. agg com nomes nas colunas
resumo = df.groupby('categoria').agg(
    total=('valor_total', 'sum'),
    media=('valor_total', 'mean'),
    vendas=('id_venda', 'count'),
)
resumo['media'] = resumo['media'].round(2)   # arredonda só essa coluna
resumo

# 6. Duas colunas de agrupamento
df.groupby(['categoria', 'pagamento_tipo'])['valor_total'].sum()
df.groupby(['categoria', 'pagamento_tipo'])['valor_total'].sum().reset_index()

# 7. Resultado direto como tabela
df.groupby('cidade', as_index=False)['valor_total'].sum()

# 8. Conferindo
print(df.groupby('cidade')['valor_total'].sum().sum() == df['valor_total'].sum())   # True
print(df.groupby('cidade').size().sum() == len(df))                                 # True

# 9. Valores em branco (tabela vendas original)
vendas.groupby('cidade').size().sum()                  # 186
vendas.groupby('cidade', dropna=False).size().sum()    # 200
```

---

## 🔎 O que observei nos dados

- Sorocaba é a cidade que mais vendeu: **R$ 101.830,00**. `Não informado` aparece como um grupo, porque os brancos foram preenchidos na Seção 4.
- Os produtos que mais faturaram: **Notebook** (R$ 140.000,00), **Cadeira Gamer** (R$ 110.400,00) e **Monitor** (R$ 54.900,00).
- Por categoria: **Informática** com 95 vendas e R$ 223.400,00, **Móveis** com 62 vendas e R$ 144.020,00, e **Áudio** com 43 vendas e R$ 35.620,00.
- Sem o `reset_index`, agrupar por duas colunas devolve uma Series com dois níveis de índice. Com ele, vira uma tabela de 3 colunas.
- As duas conferências deram `True`: a soma dos grupos é igual ao total geral, e todas as linhas caíram em algum grupo.
- Na `vendas` original, o `groupby` deu **186** linhas, e com `dropna=False` deu **200**: as 14 vendas sem cidade sumiam do agrupamento sem nenhum aviso.

---

## ⚠️ Pegadinhas

- O `groupby` **ignora os brancos** da coluna de agrupamento. Se não tratar os `NaN` antes (Seção 4), os totais por grupo ficam menores que o total geral, e nenhum erro avisa.
- O nome do grupo vira o **índice** do resultado. Para ter uma tabela comum, use `reset_index()` ou `as_index=False`.
- Dentro do `agg` ficam só os **nomes das contas** (`'sum'`, `'mean'`, `'count'`). Escrever `'mean.round(2)'` dá `AttributeError`. Ajustes de formato (`round`, `sort_values`, `reset_index`) vêm **depois** do `agg`.
- Para agrupar por mais de uma coluna, vai uma **lista** dentro do `groupby`: `['categoria', 'pagamento_tipo']`.
- `size()` conta as linhas do grupo. `count()` conta só os valores preenchidos de uma coluna. Nos dados já tratados os dois dão o mesmo número.

---

➡️ **Próxima seção:** 8. Juntar tabelas (`merge`, `concat`)
