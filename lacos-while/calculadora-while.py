def saudacao() :
    print("Olá, Boa tarde :)")




# Calculadora
saudacao()
saudacao()
saudacao()
saudacao()


opcao = -1

while opcao != 0 :
    print("Menu")
    print("\t1) Somar")
    print("\t2) Subtração")
    print("\t3) Multiplicação")
    print("\t4) Divisão")
    print("\t0) Sair")
    opcao = int(input("Opção: "))

    if opcao == 0: 
        print("Finalizando o programa ...")
    elif opcao == 1: 
        saudacao()
        print("Soma")
        n1 = float(input("Digite o primeiro número: "))
        n2 = float(input("Digite o primeiro número: "))
        resultado = n1 + n2
        print(f"Resultado da Soma: {resultado:.2f}")

    elif opcao == 2: 
        print("Subtração")
        n1 = float(input("Digite o primeiro número: "))
        n2 = float(input("Digite o primeiro número: "))
        resultado = n1 - n2
        print(f"Resultado da Subtração: {resultado:.2f}")

    elif opcao == 3: 
        print("Multiplicação")
        print("Subtração")
        n1 = float(input("Digite o primeiro número: "))
        n2 = float(input("Digite o primeiro número: "))
        resultado = n1 * n2
        print(f"Resultado da Multiplicação: {resultado:.2f}")

    elif opcao == 4: 
        print("Divisão")
        print("Subtração")
        n1 = float(input("Digite o primeiro número: "))
        n2 = float(input("Digite o primeiro número: "))
        if n2 == 0 :
            print("Indefinido - divisão por zero")
        else:
            resultado = n1 / n2
            print(f"Resultado da Subtração: {resultado:.2f}")

    else:
        print("Opção Inválida")




saudacao()