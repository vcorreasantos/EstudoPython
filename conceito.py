# Este programa recebe 4 notas, calcula a média e retorna o conceito aprovado,reprovado ou em recuperação seguindo os seguintes parametros:
# se a média for maior ou igual a 7 -> Aprovado
# se a média for menor ou igual a 4 -> Reprovado
# se a média estiver entre maior que 4 e menor que 7, esta de Recuperação.

nota1 = input(" Digite sua Nota História:")
nota2 = input("Digite sua nota Ingles:")
nota3 = input("Digite sua nota de Portugues:")
nota4 = input("Digite sua nota de Biologia:")

nota1 = float(nota1)
nota2 = float(nota2)
nota3 = float(nota3)
nota4 = float(nota4)

media = nota1 + nota2 + nota3 + nota4
resultado = media/4

if media >= 7:
    print(f"Sua nota é {media}, Voce esta aprovado")
elif media <= 4:
    print(f"Sua nota é {media}, Voce foi reprovado")
else:
    print(f"Sua nota é {media}, Voce esta de recuperação :(")
    

