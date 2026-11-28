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

# alterar a função para devolver o dobro
def dobro(n):
    resultado = n * 2
    return resultado

# função com retorno
def devolveLivro(livro): 
    return f"Devolução: {livro}"

# crie uma função camada dobro que receba um número e imprima o seu sobro

# Código do programa
saudacao()
minhaFuncao()
imprimeNome("Eduardo")
imprimeNome("Robson")
nomeCompleto("Eduardo", "Mendes da Costa")
dobro(50)

devolucao = devolveLivro("Ação sob Fogo")
print(devolucao)

# imprima o dobro de um número através do retorno da função dobro
dobroNumero = dobro(7)
print(f"O dobro é: {dobroNumero}")