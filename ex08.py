################################################################ 
# Descrição: Ler matriz A (10 inteiros) e construir matriz C   # 
#            bidimensional com 3 colunas (A+5, fatorial de A e # 
#            quadrado de A).                                   # 
# Parâmetros de entrada: 10 números inteiros                   # 
# Valores de saída: Matriz C de duas dimensões                 # 
# Autor: Mariane Alessandra Inacio de Souza                       # 
################################################################ 
import math

vetor_a = []
print("Digite 10 elementos inteiros para a matriz A:")
for i in range(10):
    vetor_a.append(int(input(f"Elemento {i+1}: ")))

matriz_c = []
for val in vetor_a:
    col1 = val + 5
    col2 = math.factorial(val if val >= 0 else 0)
    col3 = val ** 2
    matriz_c.append([col1, col2, col3])

print("\n--- Matriz C (3 colunas) ---")
for linha in matriz_c:
    print(linha)
