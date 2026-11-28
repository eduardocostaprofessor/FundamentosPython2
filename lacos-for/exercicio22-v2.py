# 22.2) Faça um programa que imprima os números pares e ímpares de 0 a 50;

print()
print()
print("|**************************|")
print("|    Programa Números      |")
print("|         Par/Ímpar        |")
print("|       Versão 1.1         |")
print("|**************************|")
print()
print()

for x in range(0, 51) :
    # se o resto da divisão for zero o número é par
    if x % 2 == 0 :
        print(f"Número {x} é par")
    else: 
        print(f"Número {x} é ímpar")

print()
print("Fim do Programa")