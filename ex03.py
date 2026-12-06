################################################################ 
# Descrição: Ler 15 elementos inteiros (matriz A), construir   # 
#            matriz B com o fatorial de cada elemento e        # 
#            apresentar B em ordem crescente.                  # 
# Parâmetros de entrada: 15 números inteiros                   # 
# Valores de saída: Elementos da matriz B ordenados (crescente)# 
# Autor: Mariana Alessandra Inacio de Souza                       # 
################################################################ 
import math

vetor_a = []
print("Digite 15 elementos inteiros:")
for i in range(15):
    num = int(input(f"Elemento {i+1}: "))
    vetor_a.append(num)

vetor_b = []
for num in vetor_a:
    fatorial = math.factorial(num if num >= 0 else 0)
    vetor_b.append(fatorial)

vetor_b.sort()

print("\n--- Matriz B (Fatoriais em ordem crescente) ---")
print(vetor_b)
