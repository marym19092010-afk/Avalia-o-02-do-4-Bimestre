################################################################ 
# Descrição: Construir um programa que leia uma matriz A de     # 
#            uma dimensão com 30 elementos inteiros e          # 
#            apresente a quantidade de valores pares e ímpares.# 
# Parâmetros de entrada: 30 números inteiros                   # 
# Valores de saída: Quantidade de valores pares e ímpares        # 
# Autor: Mariane Alessandra Inacio de Souza                    # 
################################################################ 

vetor_a = []
print("Digite 30 elementos inteiros:")
for i in range(30):
    num = int(input(f"Elemento {i+1}: "))
    vetor_a.append(num)

pares = 0
impares = 0

for num in vetor_a:
    if num % 2 == 0:
        pares += 1
    else:
        impares += 1

print(f"\nQuantidade de valores pares: {pares}")
print(f"Quantidade de valores ímpares: {impares}")
