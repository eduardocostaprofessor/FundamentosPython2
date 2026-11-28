#  Receba nome, peso e altura. Calcule IMC.

# Entrada
nome = input("Digite seu nome: ")
peso = float(input("Digite o seu peso: "))
altura = float(input("Digite sua altura"))

# Processamento
#  IMC = peso (kg) / [altura (m) × altura (m)]
imc = peso / (altura * altura)


#Saída
print(f"IMC: {imc:.2f}")