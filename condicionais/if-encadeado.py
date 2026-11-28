# Programa viagem ao parque
print()
print()
print("|**************************|")
print("|    Programa Viagem       |")
print("|         Ao Parque        |")
print("|       Versão 1.0         |")
print("|**************************|")
print()
print()
# Dirigir o próprio veículo 
# Ir de Uber
# Carona
#Opção Inválida

print("Menu:")
print("\t1) Carro Próprio")
print("\t2) Uber")
print("\t3) Carona")
print("\t4) Bicicleta")
print("\t5) À Canela")
opcao = int( input("Opção: ") )

# informe a opção escolhida pelo usuário
if opcao == 1: 
    print("Você decidiu ir de carro próprio")
elif opcao == 2: 
    print("Você decidiu ir de Uber")
elif opcao == 3:
    print("Você decidiu ir de Carona")
elif opcao == 4: 
    print("Você decidiu ir de Bicicleta")
elif opcao == 5: 
    print("Você decidiu ir de a pé")
else:
    print("Opção Inválida")

# Adicionar mais duas opções de viagem. Exemplo: Moto, Bicicleta