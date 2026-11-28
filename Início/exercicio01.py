#1. Receba a idade em anos e imprima em meses, dias, horas e minutos.

# Padrões de escrita de variáveis, funções etc em programação
# Pascal Case   - Idade Da Pessoa - Maiúscula desde a primeira palavra
# Camel Case    - idade Da Pessoa - Maiúscula desde a segunda palavra
# Snake Case    - idade_da_pessoa - underline para separar cada palavra
# Kebab Case    - idade-da-pessoa - tracinho para separar cada palavra

# números, textos e booleanos
# Entrada
idade = int(input("Digite a idade: ")) #pega o texto e converte para número inteiro
# processamento
idadeEmMeses = idade * 12
idadeEmDias = idade * 365
idadeEmHoras = idadeEmDias * 24
idadeEmMinutos = idadeEmHoras * 60

# saída
print() # pular linha
print(f"Sua idade em meses é: {idadeEmMeses} meses 🔥")
print(f"Sua idade em dias é: {idadeEmDias} dias")
print(f"Sua idade em Horas é: {idadeEmHoras} horas")
print(f"Sua idade em Horas é: {idadeEmMinutos} minutos")