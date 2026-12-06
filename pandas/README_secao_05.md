# 🐼 Seção 5 — Criar e transformar colunas

Como criar colunas novas a partir das que já existem: operações entre colunas, busca de valores com `map`, regras próprias com `apply` e transformação de texto.

Dados usados: `dados/vendas.csv` e `dados/produtos.csv`, lidos na Seção 1 como `vendas` e `produtos`. A base é a tabela `vendas_limpa`, criada na Seção 4 (com os brancos já preenchidos).

---

## 📋 Comandos

| Comando | O que faz | O que devolve |
|---|---|---|
| `produtos.set_index('id_produto')['preco']` | Cria uma Series em que o `id_produto` aponta para o preço | Series |
| `df['id_produto'].map(precos)` | Para cada valor, procura o correspondente numa Series | Series |
| `df['pagamento'].map({...})` | Troca cada valor usando um dicionário | Series |
| `df['quantidade'] * df['preco']` | Operação entre colunas, linha a linha | Series |
| `df['valor_total'].apply(funcao)` | Roda uma função sua em cada valor da coluna | Series |
| `df['cliente'].str.upper()` | Aplica funções de texto na coluna inteira | Series |
| `df.rename(columns={'a': 'b'})` | Renomeia colunas | DataFrame novo |
| `df.drop(columns=['coluna'])` | Remove colunas | DataFrame novo |
| `.copy()` | Faz uma cópia independente da tabela | DataFrame |

---

## 💻 Código

```python
df = vendas_limpa.copy()  # trabalha numa cópia da tabela limpa da Seção 4

# 1. Trazer preço e nome do produto com map
precos = produtos.set_index('id_produto')['preco']   # o id_produto aponta para o preço
nomes = produtos.set_index('id_produto')['produto']  # o id_produto aponta para o nome
df['preco'] = df['id_produto'].map(precos)
df['produto'] = df['id_produto'].map(nomes)

# 2. Operação entre colunas
df['valor_total'] = df['quantidade'] * df['preco']

# 3. Conferindo
df[['id_venda', 'produto', 'quantidade', 'preco', 'valor_total']].head()
print(df['preco'].isna().sum())   # 0: todo id_produto achou um preço

# 4. map com um dicionário
df['pagamento_tipo'] = df['pagamento'].map({
    'Pix': 'À vista',
    'Boleto': 'À vista',
    'Cartão': 'Parcelável',
    'Não informado': 'Desconhecido',
})
df['pagamento_tipo'].value_counts()

# 5. apply com uma função própria
def classificar(valor):
    if valor >= 2000:
        return 'Alta'
    elif valor >= 500:
        return 'Média'
    else:
        return 'Baixa'

df['faixa'] = df['valor_total'].apply(classificar)
df['faixa'].value_counts()

# 6. Transformar texto
df['cliente'].str.upper().head()

# 7. Renomear e remover colunas
df.rename(columns={'valor_total': 'valor'}).drop(columns=['pagamento_tipo']).head()
```

---

## ⚖️ Qual usar?

| Ferramenta | Quando usar | Exemplo |
|---|---|---|
| **Operação direta** | A regra cabe numa conta entre colunas | `df['quantidade'] * df['preco']` |
| **`map` com Series** | Buscar o valor correspondente numa outra tabela | `df['id_produto'].map(precos)` |
| **`map` com dicionário** | Trocar valores por outros (traduzir, agrupar) | `'Pix'` vira `'À vista'` |
| **`apply` com função** | A regra tem `if/elif/else` ou é complexa | `classificar(valor)` |
| **`.str`** | Mexer em texto | `.str.upper()` |

A operação direta é mais rápida que o `apply`. Use o `apply` quando a regra não cabe numa conta.

---

## 🔎 O que observei nos dados

- Todo `id_produto` achou um preço: depois do `map`, o `isna().sum()` de `preco` deu **0**.
- A primeira venda aparece como Monitor, 2 unidades a R$ 900,00 cada, com `valor_total` de **1800.0**.
- `pagamento_tipo`: `À vista` com 134 vendas, `Parcelável` com 55 e `Desconhecido` com 11.
- `faixa`: `Média` com 81, `Baixa` com 62 e `Alta` com 57.
- `rename` e `drop` mudaram só a tabela de resultado, e o `df` continuou igual.

---

## ⚠️ Pegadinhas

- No `map` com dicionário, **o que não está no dicionário vira `NaN`**. Se o `'Não informado'` não estivesse na lista, as 11 linhas dele ficariam em branco. Por isso a Seção 4 (valores faltantes) vem antes.
- `rename` e `drop` **não alteram a tabela original**. Para guardar a mudança, atribua o resultado: `df = df.rename(...)`.
- Trabalhar numa cópia (`.copy()`) evita mexer na tabela de origem sem querer.
- O `map` com Series faz o mesmo que um `merge` de duas tabelas, só que de outro jeito. A Seção 8 compara os dois.

---

➡️ **Próxima seção:** 6. Ordenar (`sort_values`)
