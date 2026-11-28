# 8) Faça um programa que receba o nome, cargo e salário de um funcionário. Se o
# funcionário ganhar abaixo de 1000 reais, calcule o salário acrescido de 10%. Ao final
# exiba o nome, o cargo e o salário desse funcionário.

# Entrada
nome = input("Digite seu nome: ")
cargo = input("Digite seu cargo: ")
salario = float( input("Digite seu salário: ") ) #100

# Processamento
print(f"Nome: {nome}")
print(f"Cargo: {cargo}")

if salario < 1000 : #true - calcula e exibe o novo salário
    salario = salario * 1.10 
    print(f"Novo Salário: R${salario:.2f}")
    
else : #false - Exibe salário atual, sem reajuste
    print("Salário sem direito ao reajuste")
    print(f"Salário: R${salario:.2f}")
# saída