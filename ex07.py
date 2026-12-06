################################################################ 
# Descrição: Ler matrizes A e B (15 inteiros). Construir C     # 
#            (somatório acumulado de A), D (fatorial de B) e   # 
#            E (diferença entre C-D e soma de A+B) em ordem    # 
#            crescente.                                        # 
# Parâmetros de entrada: 15 inteiros para A e 15 para B        # 
# Valores de saída: Elementos da matriz E em ordem crescente   # 
# Autor: Mariane Alessandra Inacio de Souza                                # 
################################################################ 
import math

vetor_a = []
print("Digite 15 elementos inteiros para a matriz A:")
for i in range(15):
    vetor_a.append(int(input(f"A[{i+1}]: ")))

vetor_b = []
print("\nDigite 15 elementos inteiros para a matriz B:")
for i in range(15):
    vetor_b.append(int(input(f"B[{i+1}]: ")))

vetor_c = []
soma_acumulada = 0
for val in vetor_a:
    soma_acumulada += val
    vetor_c.append(soma_acumulada)

vetor_d = []
for val in vetor_b:
    vetor_d.append(math.factorial(val if val >= 0 else 0))

vetor_e = []
for i in range(15):
    calc = (vetor_c[i] - vetor_d[i]) - (vetor_a[i] + vetor_b[i])
    vetor_e.append(calc)

vetor_e.sort()

print("\n--- Matriz E (Em ordem crescente) ---")
print(vetor_e)
