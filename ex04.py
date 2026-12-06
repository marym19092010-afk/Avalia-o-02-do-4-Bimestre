################################################################ 
# Descrição: Ler duas matrizes A e B de 10 elementos inteiros  # 
#            cada. Construir matriz C com a soma dos           # 
#            quadrados dos elementos correspondentes e         # 
#            apresentar C em ordem decrescente.                # 
# Parâmetros de entrada: 10 inteiros para A e 10 para B        # 
# Valores de saída: Matriz C apresentada em ordem decrescente  # 
# Autor: Mariane Alessandra Inacio de Souza                   # 
################################################################ 

vetor_a = []
vetor_b = []

print("Digite 10 elementos inteiros para a matriz A:")
for i in range(10):
    vetor_a.append(int(input(f"A[{i+1}]: ")))

print("\nDigite 10 elementos inteiros para a matriz B:")
for i in range(10):
    vetor_b.append(int(input(f"B[{i+1}]: ")))

vetor_c = []
for i in range(10):
    soma_quadrados = (vetor_a[i] ** 2) + (vetor_b[i] ** 2)
    vetor_c.append(soma_quadrados)

vetor_c.sort(reverse=True)

print("\n--- Matriz C (Soma dos quadrados em ordem decrescente) ---")
print(vetor_c)
