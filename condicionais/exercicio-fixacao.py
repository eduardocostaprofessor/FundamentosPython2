# solicite a temperatura para o usuário. Se estiver abaixo de 16 graus, informe ao usuário para pegar uma blusa. Ao final escreva fim do programa

#entrada
temperatura = int( input("Digite a temperatura") )  

#processamento
if temperatura <= 16 : #true
    print("Pegue uma blusa pois está frio")
    teste = 5 + 5 * 2 / 7
    print(teste)
else :  #false
    print("Pegue um")
    print("óculos de sol")

print("Fim do programa")