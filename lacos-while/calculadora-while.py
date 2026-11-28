# Funções
def somar(n1, n2):
    return n1 + n2

def subtrair(n1, n2):
    return n1 - n2

def multiplicar(n1, n2):
    return n1 * n2


def dividir(n1, n2):

    if n2 == 0 :# valida divisão por zero
        return "Indefinido - divisão por zero"
    else:
        resultado = n1 / n2
        return f"Resultado da Subtração: {resultado:.2f}"

# Calculadora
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
        print("Soma")
        n1 = float(input("Digite o primeiro número: "))
        n2 = float(input("Digite o primeiro número: "))
        resultado = somar(n1, n2)# retorno da função somar
        print(f"Resultado da Soma: {resultado:.2f}")

    elif opcao == 2: 
        print("Subtração")
        n1 = float(input("Digite o primeiro número: "))
        n2 = float(input("Digite o primeiro número: "))
        resultado = subtrair(n1,n2)
        print(f"Resultado da Subtração: {resultado:.2f}")

    elif opcao == 3: 
        print("Multiplicação")
        n1 = float(input("Digite o primeiro número: "))
        n2 = float(input("Digite o primeiro número: "))
        resultado = multiplicar(n1,n2)
        print(f"Resultado da Multiplicação: {resultado:.2f}")

    elif opcao == 4: 
        print("Divisão")
        n1 = float(input("Digite o primeiro número: "))
        n2 = float(input("Digite o segundo número: "))
        
        resultado = dividir(n1, n2)
        print(resultado) #imprime o texto retornado da função

    else:
        print("Opção Inválida")
