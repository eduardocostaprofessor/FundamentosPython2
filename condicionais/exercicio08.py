# n1 = int(input("Digite um número"))# "2"
# n2 = int(input("Digite outro número")) # "3"

# resultado = n1 + n2

# print( f"Resultado é: {resultado}" )

# 8) Faça um programa que receba o nome, cargo e salário de um funcionário. Se o
# funcionário ganhar abaixo de 1000 reais, calcule o salário acrescido de 10%. Ao final
# exiba o nome, o cargo e o salário desse funcionário.

# Entrada
nome = input("Digite seu nome: ")
cargo = input("Digite seu cargo: ")
salario = float( input("Digite seu salário: ") ) #100

# Processamento
if salario < 1000 : #true
    salario = salario * 1.10
    
else : 
    print("Salário sem direito ao reajuste")

# saída
print(f"Nome: {nome}")
print(f"Cargo: {cargo}")
print(f"Novo Salário: R${salario:.2f}")


