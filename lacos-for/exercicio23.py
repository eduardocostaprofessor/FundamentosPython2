# 23) Faça um programa que imprima na tela a tabuada de um número qualquer escolhido

# pelo usuário.

# Entrada
numero = int( input("Digite um número") ) #2

# processamento/Saída
print(f"Tabuada do {numero}") 
print()

for x in range(1, 11) :
    print(f"{numero} x {x} = {numero * x}")