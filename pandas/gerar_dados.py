from random import randint, choice, seed
from datetime import date, timedelta

seed(42)  # fixa o sorteio: todo mundo gera os mesmos dados

produtos = [
    (1, 'Notebook', 'Informática', 3500.00),
    (2, 'Mouse', 'Informática', 80.00),
    (3, 'Teclado', 'Informática', 150.00),
    (4, 'Monitor', 'Informática', 900.00),
    (5, 'Cadeira Gamer', 'Móveis', 1200.00),
    (6, 'Mesa de Escritório', 'Móveis', 650.00),
    (7, 'Fone de Ouvido', 'Áudio', 220.00),
    (8, 'Caixa de Som', 'Áudio', 340.00),
    (9, 'Webcam', 'Informática', 260.00),
    (10, 'Luminária LED', 'Móveis', 95.00),
]
clientes = ['Ana', 'Bruno', 'Carla', 'Diego', 'Elisa', 'Fábio', 'Gabi', 'Hugo', 'Iara', 'João']
cidades = ['Campinas', 'São Paulo', 'Santos', 'Sorocaba', 'Ribeirão Preto']
pagamentos = ['Pix', 'Cartão', 'Boleto']

# grava a tabela de produtos (encoding utf-8 para não quebrar os acentos)
a = open('dados/produtos.csv', 'wt', encoding='utf-8')
a.write('id_produto,produto,categoria,preco\n')
for p in produtos:
    a.write(f'{p[0]},{p[1]},{p[2]},{p[3]}\n')
a.close()

# grava a tabela de vendas
inicio = date(2026, 1, 1)  # data da primeira venda possível
a = open('dados/vendas.csv', 'wt', encoding='utf-8')
a.write('id_venda,data,id_produto,quantidade,cliente,cidade,pagamento\n')
for i in range(1, 201):  # 200 vendas
    data = inicio + timedelta(days=randint(0, 333))  # data sorteada em 2026
    cidade = choice(cidades)
    pagamento = choice(pagamentos)
    if randint(1, 100) <= 6:  # ~6% das cidades ficam em branco (valor faltante)
        cidade = ''
    if randint(1, 100) <= 6:  # ~6% das formas de pagamento ficam em branco
        pagamento = ''
    a.write(f'{i},{data},{randint(1, 10)},{randint(1, 5)},{choice(clientes)},{cidade},{pagamento}\n')
a.close()

print('Arquivos criados em dados/: produtos.csv e vendas.csv')