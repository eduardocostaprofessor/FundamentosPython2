#24) Faça um programa que imprima na tela a tabuada de 1 a 10.
# limpar tela no python
import os
os.system("cls" if os.name == "nt" else "clear")

# imprimir todas as tabuadas do 1 ao 10
for tabuada in range(1, 11) :
    print(f"Tabuada do {tabuada}")
    
    print(f"{tabuada} x 1 = {tabuada * 1}")
    print(f"{tabuada} x 2 = {tabuada * 2}")
    print(f"{tabuada} x 3 = {tabuada * 3}")
    print(f"{tabuada} x 4 = {tabuada * 4}")
    print(f"{tabuada} x 5 = {tabuada * 5}")
    print(f"{tabuada} x 6 = {tabuada * 6}")
    print(f"{tabuada} x 7 = {tabuada * 7}")
    print(f"{tabuada} x 8 = {tabuada * 8}")
    print(f"{tabuada} x 9 = {tabuada * 9}")
    print(f"{tabuada} x 10 = {tabuada * 10}")
    print()