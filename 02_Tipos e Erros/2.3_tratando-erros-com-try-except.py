

# 1 - /---------------------------- Tratando erros com try e except com dois exemplos ---------------------------- /

# Vamos simular uma situação de ValueError, onde o usuário digita um valor que não pode ser convertido para inteiro.

# gols = int(input("Quantos gols o Brasil fez?: ")) # Convertendo a variável gols de string para inteiro diretamente no input().
# print(gols)
# print(type(gols)) # Verificando o tipo da variável gols, que agora é inteiro.

# "3"

# 1.1 - Primeira tentativa de execução do código, onde o usuário digita um valor válido (3), e o código funciona corretamente.

# $ python 2.3_tratando-erros-com-try-except.py 
# Quantos gols o Brasil fez?: 3
# 3
# <class 'int'>

# 1.2 - Segunda tentativa de execução do código, onde o usuário digita um valor inválido (tres), e o código retorna um ValueError.

# $ python 2.3_tratando-erros-com-try-except.py 
# Quantos gols o Brasil fez?: tres
# Traceback (most recent call last):
#   File "C:\Users\Usuario\desktop\eudesf\Python\2.3_tratando-erros-com-try-except.py", line 7, in <module>
#     gols = int(input("Quantos gols o Brasil fez?: ")) # Convertendo a variável gols de string para inteiro diretamente no input().
# ValueError: invalid literal for int() with base 10: 'tres'


# 2 - /---------------------------- Tratando erros com try e except ---------------------------- /


# 2.1 - /---------------------------- Tratando erros com try e except sem especificar o tipo de erro ---------------------------- /

# try:
#     gols = int(input("Quantos gols o Brasil fez?: "))
#     print(gols)
#     print(type(gols))
# except:
#     print("Algo deu errado!")

# Quando estamos utilizand o try except sem especificar o tipo de erro, 
# o Python vai capturar qualquer tipo de erro que ocorra dentro do bloco try, e executar o bloco except.

# 2.2 - /---------------------------- Tratando erros com try e except especificando o tipo de erro ---------------------------- /

# try:
#     gols = int(input("Quantos gols o Brasil fez?: "))
#     print(gols)
#     print(type(gols))
# except ValueError:        # Acrescentando o tipo de erro que queremos capturar, nesse caso, ValueError.
#     print("Você precisa digitar um número inteiro!")


# Obs: Existem três formas de trabalhar com o except, que são:
# 1 - except: Captura qualquer tipo de erro que ocorra dentro do bloco try 
# 2 - except Exception: Captura qualquer tipo de erro que ocorra dentro do bloco try, mas é mais específico que o except.
# 3 - except Exception as e: Captura qualquer tipo de erro que ocorra dentro do bloco try, 
# mas é mais específico que o except, e ainda permite acessar a mensagem de erro através da variável e.

# try:
#     gols = int(input("Quantos gols o Brasil fez?: "))
#     print(gols)
#     print(type(gols))
# except Exception as e:  # Captura qualquer tipo de erro que ocorra dentro do bloco try, 
#                         # mas é mais específico que o except, e ainda permite acessar a mensagem de erro através da variável e.
#     print(e)

# Mas e aí, qual é a melhor forma de tratar erros com try e except? 
# Depende do caso, mas o ideal é sempre especificar o tipo de erro que queremos capturar.
# Uma forma de fazer isso, é provocar o tipo de erro que queremos capturar, 
# e ver qual é a mensagem de erro que o Python retorna, para então especificar o tipo de erro no except.

# gols = int(input("Quantos gols o Brasil fez?: "))
# print(gols)

# Quantos gols o Brasil fez?: tres
# Traceback (most recent call last):
#   File "C:\Users\Usuario\desktop\eudesf\Python\Trilha-Python\02_Tipos e Erros\2.3_tratando-erros-com-try-except.py", line 74, in <module>
#     gols = int(input("Quantos gols o Brasil fez?: "))
# ValueError: invalid literal for int() with base 10: 'tres'

# Propositalmente eu coloquei um valor inválido (tres) para provocar o erro ValueError, e assim poder especificar o tipo de erro no except.

# try:
#     gols = int(input("Quantos gols o Brasil fez?: "))
#     print(gols)
#     print(type(gols))
# except ValueError:
#     print("Você precisa digitar um número inteiro!")

# Então, o erro espeficado no except é o ValueError, que é o erro que ocorre quando tentamos converter uma string que não representa um número em um tipo numérico.

# try:
#     gols = int(input("Quantos gols o Brasil fez?: "))

#     if gols >= 3:
#         print(f"O Brasil fez muitos gols!")
#     elif gols == 1 or gols == 2:
#         print(f"O Brasil marcou, mas poderia ter marcado mais!")
#     else:
#         print(f"O Brasil não marcou nenhum gol!")
# except ValueError:
#     print("Você precisa digitar um número inteiro!")

# É possível também que tenhamos mais de um tipo de erro que queremos capturar, nesse caso, podemos utilizar o except com múltiplos tipos de erro.

# try:
#     gols: int = int(input("Quantos gols o Brasil fez?: "))
#     jogos: int = int(input("Em quantos jogos: "))

#     media: float = gols / jogos

#     print(f"A média de gols por jogo: {media}")
# except ValueError:
#     print("Você precisa digitar um número inteiro!")
# except ZeroDivisionError:
#     print("O número de jogos não pode ser zero!") 

# Fluxo de construção do código:
# 1. O que pode dar errado no trecho?
# 2. O que o python gera nessa situação?
# 3. O eu quero mostrar para o usuário?

# É válido lembrar que o erro é executado por bloco, então, se o usuário digitar um valor inválido no primeiro input, 
# o segundo input não será executado, e o bloco except será executado.

# ------------------------------ Mas se o usuário quiser uma chance para digitar novamente? ------------------------------ /

# A solução é utilizar um loop while, para que o usuário tenha a chance de digitar novamente, caso digite um valor inválido.

# numero_valido: bool = False

# # white not numero_valido: # também é possível utilizar while numero_valido == False: ou while not numero_valido:
# while numero_valido == False:
#     try:
#         gols: int = int(input("Quantos gols o Brasil fez?: "))
#         numero_valido = True
#     except ValueError:

#         print("Você precisa digitar um número inteiro!")
# print(f"O Brasil fez {gols} gols!")


# / -------------------------- Utilizando For, While e Except ---------------------------- /
# total_gols: int = 0

# for jogo in range(1, 4):
#     numero_valido: bool = False
#     while numero_valido == False:
#         try:
#             gols: int = int(input(f"Quantos gols o Brasil fez no jogo {jogo}?: "))
#             numero_valido = True
#         except ValueError:
#             print("Você precisa digitar um número inteiro!")
#     total_gols += gols # é igual a total_gols = total_gols + gols
# print(f"O total de gols do Brasil nos 3 jogos foi: {total_gols}")


# total_gols: int = 0
# total_jogos: int = 3


# for jogo in range(1, total_jogos + 1): # Lembrando que o range(1, 4) vai gerar os números 1, 2 e 3, representando os 3 jogos.
#     numero_valido: bool = False
#     while numero_valido == False:
#         try:
#             gols: int = int(input(f"Quantos gols o Brasil fez no jogo {jogo}?: "))
#             numero_valido = True
#         except ValueError:
#             print("Você precisa digitar um número inteiro!")
#     total_gols += gols
#     if gols == 0:
#         print(f"O Brasil não marcou nenhum gol no jogo {jogo}.\n")
#     elif gols == 1:
#         print(f"O Brasil marcou 1 gol no jogo {jogo}.\n")
#     else:
#         print(f"O Brasil marcou {gols} gols no jogo {jogo}.\n")
# print(f"O total de gols do Brasil nos {total_jogos} jogos foi: {total_gols}\n")
# media: float = total_gols / len(range(1, total_jogos + 1)) # ao invés de colocarmos total_gols / 3, podemos utilizar len(range(1, 4)), que vai retornar o tamanho do range, que é 3.
# print(f"A média de gols do Brasil nos {total_jogos} jogos foi: {media:.2f}\n")

# nota_valida: bool = False
# while nota_valida == False:
#     try:
#         nota_jogador = input("Digite a nota do jogador: ")
#         nota_jogador = float(nota_jogador)
#         if nota_jogador < 0 or nota_jogador > 10:
#             print("A nota do jogador deve ser entre 0 e 10!")
#         else:
#             nota_valida = True
#     except ValueError:
#         print("Você precisa digitar um número!")
# print(f"A nota do jogador é: {nota_jogador}")


# Versão 1 app Sorvete
# sorvete = input("Você quer sorvete? (sim/não): ")
# if sorvete.lower() == "sim":
#     print("Escolha o sabor do sorvete: ")
#     print("Digite 1 para o Sabor Morango ")
#     print("Digite 2 para o Sabor Chocolate ")
#     print("Digite 3 para o Sabor Maracujá ")
#     teste_sabor: bool = False
#     while not teste_sabor:
#         try:
#             sabor = int(input("Digite o número que corresponde ao sabor que você deseja: "))
#             if sabor == 1:
#                 print("Você escolheu Morango, e o valor é de R$ 3,50")
#                 teste_sabor = True
#                 troco = str(input("Você precisa de troco? (sim/não): "))
#                 if troco == "sim":
#                     money = int(input("Pra quanto? "))
#                     print(f"Ok! Aqui está o seu troco R$ {money - 3.5}")
#             elif sabor == 2:
#                 print("Você escolheu Chocolate e o valor é de R$ 4,00")
#                 teste_sabor = True
#                 troco = str(input("Você precisa de troco? (sim/não): "))
#                 if troco == "sim":
#                     money = int(input("Pra quanto? "))
#                     print(f"Ok! Aqui está o seu troco R$ {money - 4}")
#                 else:
#                     print("Nem tenho pra trocar, oh! ")
#             elif sabor == 3:
#                 print("Você escolheu de Maracujá e o valor é de R$ 3,00")
#                 teste_sabor = True
#                 troco = str(input("Você precisa de troco? (sim/não): "))
#                 if troco == "sim":
#                     money = int(input("Pra quanto? "))
#                     print(f"Ok! Aqui está o seu troco R$ {money - 3}")
#             else:
#                 print("Número inválido. Escolha 1, 2 ou 3.")
#         except ValueError:
#             print("Você precisa dizer um número válido")
#     print("Obrigado, até a próxima!")
# else:
#     print("Nem queria te vender mesmo!")

# Versão 2 app Sorvete

sabores = {
    1: ("Morango", 3.50),
    2: ("Chocolate", 4.00),
    3: ("Maracujá", 3.00),
}

sorvete = input("Você quer sorvete? (sim/não): ")

if sorvete.lower() == "sim":
    print("Escolha o sabor do sorvete:")
    for numero, (nome, preco) in sabores.items():
        print(f"Digite {numero} para o Sabor {nome} (R$ {preco:.2f})")

    teste_sabor = False
    while not teste_sabor:
        try:
            sabor = int(input("Digite o número que corresponde ao sabor que você deseja: "))

            if sabor in sabores:
                nome, preco = sabores[sabor]
                print(f"Você escolheu {nome}, e o valor é de R$ {preco:.2f}")
                teste_sabor = True

                troco = input("Você precisa de troco? (sim/não): ").lower()
                if troco == "sim":
                    money = float(input("Pra quanto? "))
                    if money >= preco:
                        print(f"Ok! Aqui está o seu troco R$ {money - preco:.2f}")
                    else:
                        print("Esse valor não dá nem pra pagar o sorvete, oh!")
                else:
                    print("Perfeito, obrigado!")
            else:
                print("Número inválido. Escolha 1, 2 ou 3.")

        except ValueError:
            print("Você precisa dizer um número válido")

    print("Obrigado, até a próxima!")
else:
    print("Nem queria te vender mesmo!")
