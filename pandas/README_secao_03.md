# 🐼 Seção 3 — Filtrar

Como escolher apenas as linhas que atendem a uma condição. A ideia é sempre a mesma: criar uma condição que dá `True` ou `False` para cada linha e manter só as linhas `True`.

Dados usados: `dados/vendas.csv` (200 vendas, 7 colunas), lido na Seção 1 como `vendas`.

---

## 📋 Comandos

| Comando | O que faz | O que devolve |
|---|---|---|
| `vendas['quantidade'] > 3` | Cria a condição (a "máscara" de `True`/`False`) | Series de `True`/`False` |
| `vendas[condição]` | Filtra: mantém só as linhas `True` | DataFrame |
| `vendas[vendas['cidade'] == 'Campinas']` | Filtra por texto | DataFrame |
| `(condição).sum()` | Conta quantas linhas passam no filtro (`True` vale 1) | Número |
| `(cond1) & (cond2)` | Filtra com as duas condições ao mesmo tempo (E) | Condição |
| `(cond1) \| (cond2)` | Filtra com uma condição OU a outra | Condição |
| `vendas['cidade'].isin([...])` | Filtra por vários valores possíveis | Condição |
| `vendas.query("texto")` | Escreve o filtro como texto | DataFrame |
| `vendas.query('quantidade >= @minimo')` | Usa uma variável do notebook dentro do `query` | DataFrame |
| `a.equals(b)` | Confere se dois DataFrames são iguais | `True` ou `False` |

---

## 💻 Código

```python
vendas['quantidade'] > 3                    # a condição sozinha: True ou False para cada linha
vendas[vendas['quantidade'] > 3]            # só as linhas onde a condição é True
vendas[vendas['cidade'] == 'Campinas']      # filtro por texto (== compara, = só atribui)
(vendas['cidade'] == 'Campinas').sum()      # quantas linhas passam no filtro

# duas condições
vendas[(vendas['cidade'] == 'Campinas') & (vendas['quantidade'] >= 3)]                 # E
vendas[(vendas['cidade'] == 'Campinas') | (vendas['cidade'] == 'Santos')]              # OU

# isin: vários valores possíveis
vendas[vendas['cidade'].isin(['Campinas', 'Santos'])]

# query: o filtro escrito como texto
vendas.query("cidade == 'Campinas' and quantidade >= 3")
minimo = 3
vendas.query('quantidade >= @minimo')

# conferindo que as formas diferentes dão o mesmo resultado
a = vendas[(vendas['cidade'] == 'Campinas') & (vendas['quantidade'] >= 3)]
b = vendas.query("cidade == 'Campinas' and quantidade >= 3")
c = vendas[vendas['cidade'].isin(['Campinas', 'Santos'])]
d = vendas[(vendas['cidade'] == 'Campinas') | (vendas['cidade'] == 'Santos')]
print(a.equals(b))  # True
print(c.equals(d))  # True

# pegadinha: os valores em branco entram no !=
vendas[vendas['pagamento'] != 'Pix']['pagamento'].isna().sum()
```

---

## ⚖️ Mesmo filtro, jeitos diferentes

| Com colchetes | Com `isin` ou `query` |
|---|---|
| `vendas[(cond1) & (cond2)]` | `vendas.query("cond1 and cond2")` |
| `vendas[(c == 'A') \| (c == 'B')]` | `vendas[c.isin(['A', 'B'])]` |

| | Filtro com colchetes | `query` |
|---|---|---|
| E / OU | `&` e `\|` | `and` e `or` |
| Parênteses em cada condição | **Obrigatórios** | Não precisa |
| Variável do notebook | Usa direto | Usa com `@` |

---

## 🔎 O que observei nos dados

- A condição (`vendas['quantidade'] > 3`) sozinha é uma **Series de `True`/`False`**, e o filtro devolve só as linhas `True`.
- O `.sum()` da condição dá o mesmo número de linhas que o filtro devolve.
- `&` e `query` deram o **mesmo resultado**, e `isin` e `|` também (`equals` devolveu `True` nos dois casos).
- Com `!=`, os **valores em branco entram no resultado**: a quantidade de `NaN` em `pagamento` depois do filtro é igual à quantidade de brancos da coluna inteira. O motivo é que `NaN != 'Pix'` é verdadeiro. Isso vira assunto na Seção 4.

---

## ⚠️ Pegadinhas

- Com duas condições, use `&` e `|` (e **não** `and` e `or`) e coloque cada condição **entre parênteses**. Sem os parênteses dá `TypeError`.
- No `query` é o contrário: `and` e `or` dentro do texto.
- `==` compara e `=` atribui.
- Um filtro com `!=` mantém os valores em branco, porque eles são diferentes de qualquer valor.

---

➡️ **Próxima seção:** 4. Valores faltantes (`isna`, `fillna`, `dropna`)
