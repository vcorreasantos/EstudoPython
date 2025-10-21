# Vamos trabalhar com as 5 operaçoes aritméticas
# Iremos pedir ao usuario 2 valores para realizar nossas operaçoes

valor1 = input("Digite um número inteiro:")
valor2 = input("Digite outro número inteiro:")

# conveter as variaveis para valor inteiro
valor1 = int(valor1)
valor2 = int(valor2)

soma = valor1 + valor2
subtrair = valor1 + valor2
multiplicar = valor1 + valor2
dividir = valor1 + valor2
resto = valor1 % valor2

# Vamos apresentar o resultado fazendo uma
# interpolação entre textos e as variaveis 
# mostrando o texto literalmente e o conteúdo 
# das variaveis. Ultilizaremos o comando print com o tipo f -> format

print(f"O resultado da soma é {soma}")
print(f"O resultado da subtração é {subtrair}")
print(f"O resultado da multiplicação é {multiplicar}")
print(f"O resultado da divisão é {dividir}")
print(f"O resultado do resto é {resto}")





