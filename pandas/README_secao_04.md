# 🐼 Seção 4 — Valores faltantes

Como encontrar e tratar valores em branco. O pandas mostra um valor em branco como `NaN`.

Dados usados: `dados/vendas.csv` (200 vendas, 7 colunas), lido na Seção 1 como `vendas`. As colunas `cidade` e `pagamento` têm brancos de propósito (criados pelo `gerar_dados.py`).

---

## 📋 Comandos

| Comando | O que faz | O que devolve |
|---|---|---|
| `vendas.isna()` | Marca `True` onde o valor está em branco | DataFrame de `True`/`False` |
| `vendas.isna().sum()` | Conta quantos brancos tem em cada coluna (`True` vale 1) | Series |
| `(vendas.isna().sum() / len(vendas) * 100).round(1)` | Porcentagem de brancos em cada coluna | Series |
| `vendas[vendas['cidade'].isna()]` | Mostra as linhas com a cidade em branco | DataFrame |
| `.notna()` | O contrário do `isna()`: `True` onde **tem** valor | Series ou DataFrame |
| `vendas['pagamento'].value_counts(dropna=False)` | Conta os valores incluindo os `NaN` | Series |
| `vendas.dropna()` | Descarta toda linha que tenha **qualquer** branco | DataFrame novo |
| `vendas.dropna(subset=['cidade'])` | Descarta só as linhas com branco nas colunas indicadas | DataFrame novo |
| `.fillna(valor)` | Preenche os brancos com um valor | Series ou DataFrame novo |
| `.copy()` | Faz uma cópia independente da tabela | DataFrame |
| `.mean()` | Calcula a média (útil para preencher números) | Número |

---

## 💻 Código

```python
# 1. Onde estão os brancos
vendas.isna().head()                                  # True onde está em branco
vendas.isna().sum()                                   # quantidade de brancos por coluna
(vendas.isna().sum() / len(vendas) * 100).round(1)    # porcentagem de brancos por coluna

# 2. Ver as linhas com branco
vendas[vendas['cidade'].isna()]                       # linhas com cidade em branco
vendas['pagamento'].value_counts(dropna=False)        # conta os valores e mostra os NaN

# 3. dropna: descartar linhas
vendas.dropna().shape                                 # remove linhas com QUALQUER branco
vendas.dropna(subset=['cidade']).shape                # remove só quem tem cidade em branco

# 4. fillna: preencher os brancos
vendas_limpa = vendas.copy()                          # cópia, para não mexer na tabela original
vendas_limpa['cidade'] = vendas_limpa['cidade'].fillna('Não informado')
vendas_limpa['pagamento'] = vendas_limpa['pagamento'].fillna('Não informado')

# 5. Conferindo
vendas_limpa.isna().sum()                             # tudo zero
vendas.isna().sum()                                   # a original continua com os brancos

# 6. Preencher número com a média
notas = pd.Series([10, None, 30])
notas.fillna(notas.mean())                            # o branco vira 20.0
```

---

## ⚖️ `dropna` x `fillna`

| | `dropna` | `fillna` |
|---|---|---|
| O que faz | Descarta as linhas com branco | Preenche o branco com um valor |
| Vantagem | Fica só com dados reais | Mantém todas as linhas |
| Custo | Perde dados | Pode inventar informação |
| Quando usar | Poucas linhas afetadas e coluna essencial | Muitas linhas afetadas, ou a linha tem outras informações úteis |
| Valor de preenchimento | | Texto: um rótulo (`'Não informado'`). Número: média, mediana ou 0, conforme o sentido da coluna |

---

## 🔎 O que observei nos dados

- `cidade` tem **14** brancos (7,0%) e `pagamento` tem **11** (5,5%), os mesmos números que o `info()` indicou na Seção 1.
- O `value_counts()` normal escondia os brancos. Com `dropna=False` aparece uma linha `NaN` com 11.
- `vendas.dropna()` passou de 200 para **175** linhas (perdeu 25 vendas), e `dropna(subset=['cidade'])` ficou com **186**.
- Depois do `fillna`, `vendas_limpa` ficou com **zero** brancos, e a `vendas` original continuou com os 25 (14 + 11).
- Preenchendo `[10, None, 30]` com a média, o branco virou `20.0`.

---

## ⚠️ Pegadinhas

- `dropna()` e `fillna()` **não alteram a tabela original**: devolvem uma tabela nova. Por isso o resultado é guardado numa variável (`vendas_limpa`).
- `dropna()` sem `subset` descarta a linha se **qualquer** coluna estiver em branco, e pode eliminar muito mais do que parece.
- `value_counts()` sem `dropna=False` esconde os brancos.
- Média só serve para colunas numéricas. Para texto, preencha com um rótulo.
- Preencher é uma decisão que muda a análise. Vale registrar o que foi feito, como o `'Não informado'` acima.
- Na Seção 3, o filtro `!=` deixava os brancos entrarem no resultado. Preenchendo com `fillna` antes, eles passam a ser um valor de verdade (`'Não informado'`).

---

➡️ **Próxima seção:** 5. Criar e transformar colunas (operações, `map`, `apply`)
