# 22) Faça um programa que imprima os números ímpares de 0 a 50;

print()
print()
print("|**************************|")
print("|    Programa Números      |")
print("|         Ímpares          |")
print("|       Versão 1.0         |")
print("|**************************|")
print()
print()

# for x in range(1, 51, 2) :
#     # imprimime os números de 2 em 2 começando pelo número 1
#     print(f"Número atual: {x}")

    # variação da mesma solução
for x in range(0, 51) :
    # se o número atual for ímpar imprime senão vai pro próximo sem imprimir
    if x % 2 == 1 :
        print(f"Número ímpar: {x}")
    
#todo número módulo de 2 ou é 0 (par) ou é 1(ímpar)
print()
print("Fim do Programa")

#      
# 4 |_2_
# 0   2 

# 4 % 2 Resultado é  0

# 5  |_2_
# 1    5
# 0
# 4 % 2 Resultado é  0