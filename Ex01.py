################################################################ 
# Descrição: Escrever um programa que leia 25 elementos         # 
#            (valores reais) para temperaturas em graus        # 
#            Celsius e armazene em um vetor A, construindo um  # 
#            vetor B com a conversão para Fahrenheit.          # 
# Parâmetros de entrada: 25 valores reais (temperaturas em C)  # 
# Valores de saída: Elementos dos vetores A e B                  # 
# Autor: Mariane Alessandra inacio de Souza         # ################################################################ 

vetor_a = []
print("Digite 25 temperaturas em graus Celsius:")
for i in range(25):
    temp = float(input(f"Temperatura {i+1}: "))
    vetor_a.append(temp)

vetor_b = []
for c in vetor_a:
    f = (c * 9/5) + 32
    vetor_b.append(f)

print("\n--- Matriz/Vetor A (Celsius) ---")
print(vetor_a)
print("\n--- Matriz/Vetor B (Fahrenheit) ---")
print(vetor_b)
