#24) Faça um programa que imprima na tela a tabuada de 1 a 10.

# imprimir todas as tabuadas do 1 ao 10
for tabuada in range(1, 11) :
    print(f"Tabuada do {tabuada}")

    for i in range(1, 11): 
        print(f"{tabuada} x {i} = {tabuada * i}")

    print()