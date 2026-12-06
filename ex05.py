################################################################ 
# Descrição: Ler matriz A de 6 elementos reais. Construir      # 
#            matriz B alternando posições pares e ímpares.     # 
# Parâmetros de entrada: 6 números reais                       # 
# Valores de saída: Elementos das matrizes A e B               # 
# Autor: Mariane Alessandra Inacio de Souza                     # 
################################################################ 

vetor_a = []
print("Digite 6 elementos reais para a matriz A:")
for i in range(6):
    vetor_a.append(float(input(f"A[{i+1}]: ")))

vetor_b = [0.0] * 6
for i in range(6):
    if i % 2 == 0:  # Posição par de B recebe posição ímpar de A
        if i + 1 < 6:
            vetor_b[i] = vetor_a[i+1]
        else:
            vetor_b[i] = vetor_a[i]
    else:  # Posição ímpar de B recebe posição par de A
        if i - 1 >= 0:
            vetor_b[i] = vetor_a[i-1]

print("\n--- Matriz A ---")
print(vetor_a)
print("\n--- Matriz B ---")
print(vetor_b)
