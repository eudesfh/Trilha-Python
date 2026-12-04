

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
#   File "C:\Users\eudes.filho\desktop\eudesf\Python\2.3_tratando-erros-com-try-except.py", line 7, in <module>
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

try:
    gols = int(input("Quantos gols o Brasil fez?: "))
    print(gols)
    print(type(gols))
except Exception as e: # Captura qualquer tipo de erro que ocorra dentro do bloco try, mas é mais específico que o except, e ainda permite acessar a mensagem de erro através da variável e.
    print(e)


