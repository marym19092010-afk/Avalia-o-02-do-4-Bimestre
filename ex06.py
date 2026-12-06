################################################################ 
# Descrição: Ler matriz A (10 strings) e B (15 strings), unir  # 
#            em C (25 elementos) e apresentar C em ordem       # 
#            decrescente.                                      # 
# Parâmetros de entrada: 10 strings (A) e 15 strings (B)       # 
# Valores de saída: Elementos da matriz C em ordem decrescente # 
# Autor: Mariane Alessandra Inacio de Souza                       # 
################################################################ 

vetor_a = []
print("Digite 10 strings para a matriz A:")
for i in range(10):
    vetor_a.append(input(f"A[{i+1}]: "))

vetor_b = []
print("\nDigite 15 strings para a matriz B:")
for i in range(15):
    vetor_b.append(input(f"B[{i+1}]: "))

vetor_c = vetor_a + vetor_b
vetor_c.sort(reverse=True)

print("\n--- Matriz C (Junção em ordem decrescente) ---")
print(vetor_c)
