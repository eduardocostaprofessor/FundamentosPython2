# definição das funções
def saudacao() :
    print("Olá")

# Crie uma função com nome que você quiser que printe qualquer coisa
# logo em seguida você deverá chamar esta função 

def minhaFuncao():
    print("Eu sou uma nova função!")

def imprimeNome(nome):
    print(f"Nome informado: {nome}")

def nomeCompleto(nome, sobrenome):
    print(f"Nome: {nome}")
    print(f"Sobrenome: {sobrenome}")
    print(f"Nome Completo: {nome} {sobrenome}")

def dobro(n):
    print(f"Dobro de {n} é {n * 2}")


# crie uma função camada dobro que receba um número e imprima o seu sobro

# Código do programa
saudacao()
minhaFuncao()
imprimeNome("Eduardo")
imprimeNome("Robson")
nomeCompleto("Eduardo", "Mendes da Costa")