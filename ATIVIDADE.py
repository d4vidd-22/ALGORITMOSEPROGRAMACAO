#region Algoritmos de Busca Linear e Binaria


import time
# 1. Preparação dos Dados
# Criação de lista ordenada com 50 milhões de registros
# (Ajustar para 10 milhões caso haja limitação de hardware)
print("Gerando estrutura de dados^^.")
dataset = list(range(0, 50000000))
alvo = 9303000
# 2. Análise da Busca Linear
print("Executando Busca Linear^^.")
inicio_linear = time.time()

for i in range(len(dataset)):
    if dataset[i] == alvo:
        print(f"{alvo} encontra na pos {i}")
        break



fim_linear = time.time()
delta_linear = fim_linear - inicio_linear
print(f"Tempo de execução (Linear): {delta_linear:.5f} segundos")

print("Executando Busca Binária^^.")
inicio_binaria = time.time()

minimo = 0
maximo = len(dataset) - 1

# precisa fazer sort
# dataset.sort()
# Como ja é gerada em ordem crescente é desnecessário ordenar novamente

while minimo <= maximo:
    meio = (minimo  + maximo) // 2
    if dataset[meio] == alvo:
        print(f"{alvo} encontra na pos {meio}")
        break
    elif dataset[meio] < alvo:
        minimo = meio + 1
    else:
        maximo = meio - 1

fim_binaria = time.time()
delta_binaria = fim_binaria - inicio_binaria
print(f"Tempo de execução (Binária): {delta_binaria:.5f} segundos")

#endregion

#region Clean Code


print("Sistema iniciado")
produtos = []
valoresDosProdutos = []
custo = 0
nomeCliente = input("Qual o seu nome? ")
while True:
    nomeDoProduto = input("Digite o nome do prod (ou pare para sair): ")
    if nomeDoProduto == "pare":
        break
    valor = float(input("Digite o valor: "))
    produtos.append(nomeDoProduto)
    valoresDosProdutos.append(valor)
    custo += valor
desconto = 0
if nomeCliente == "João":
    desconto = 10
if custo > 100:
    desconto = desconto + 5
if nomeCliente == "João" and custo > 500:
    desconto = 200
totalPagar = custo - (custo * (desconto / 100))

print("Total:", custo)
print("A pagar:", totalPagar)
#endregion