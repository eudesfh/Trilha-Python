

# gols = input("Quantos gols o Brasil fez?: ")
# print(gols)

# O Input por natureza é uma string, então precisamos converter para inteiro para poder fazer operações matemáticas com ele.

# 1 - /---------------------------- Simiulação de uma situação de TypeError ---------------------------- /

# Simulando uma situação de TypeError, vamos tentar somar a variável gols com um número inteiro.

# total = gols + 2
# print(f"Total de gols: {total}")

# Traceback (most recent call last):
#   File "c:\Users\usuario\desktop\user\Python\2.2_convertendo-de-tipos-e-inputs.py", line 10, in <module>
#     total = gols + 2
#             ~~~~~^~~
# TypeError: can only concatenate str (not "int") to str


# 2 - /---------------------------- Conversão de tipos de dados na variável gols ---------------------------- /

# gols_texto = input("Quantos gols o Brasil fez?: ")
# gols = int(gols_texto) # Convertendo a variável gols_texto de string para inteiro.
# total = gols + 1
# print(f"Total de gols: {total}")


# 3 - /---------------------------- Conversão de forma direta no input() ---------------------------- /

# gols = int(input("Quantos gols 2o Brasil fez?: ")) # Convertendo a variável gols de string para inteiro diretamente no input().
# total = gols + 1
# print(f"Total de gols: {total}")


# 4 - /---------------------------- Conversão de tipos de dados na variável gols com float ---------------------------- /


# media_texto = input("Qual foi a média de gols do Brasil?: ")
# media = float(media_texto) # Convertendo a variável media_texto de string para float.

# print(f"A média de gols do Brasil foi: {media}")
# print(type(media)) # Verificando o tipo da variável media, que agora é float.


# 5 - /---------------------------- Conversão de forma direto no input() utilizando o type hint ---------------------------- /


# media: float = float(input("Qual foi a média de gols do Brasil?: ")) # Convertendo a variável media de string para float diretamente no input().
# print(f"A média de gols do Brasil foi: {media}")


# obs: O type hint não converte o tipo da variável, ele apenas indica o tipo esperado. A conversão real é feita pela função float().

# É bom ressaltar que as conversões tem suas regras, então, caso eu tente converter 
# uma string "Três" em Inteiro ou Float, o Python vai me retornar um ValueError, 
# pois não é possível converter uma string que não representa um número em um tipo numérico.

# 6 - /---------------------------- Exemplo com IF depois da conversão ---------------------------- /

# gols: int = int(input("Quantos gols o Brasil fez?: ")) # Convertendo a variável gols de string para inteiro diretamente no input().

# if gols >= 3:
#     print(f"O Brasil fez muitos gols!")
# elif gols == 1 or gols == 2:
#     print(f"O Brasil marcou, mas poderia ter marcado mais!")
# else:
#     print(f"O Brasil não marcou nenhum gol!")

# Nesse caso, note que na regra do IF, a variável gols já é do tipo inteiro, 
# então podemos fazer comparações numéricas com ela sem problemas, caso contrário, 
# se a variável gols fosse uma string, o Python retornaria um TypeError,

# 7 - /---------------------------- Exemplo com total de gols ---------------------------- /

# total_gols = 0

# for jogo in range(1, 4): # Lembrando que o range(1, 4) vai gerar os números 1, 2 e 3, representando os 3 jogos.
#     gols: int = int(input(f"Quantos gols o Brasil fez no jogo {jogo}?: ")) # Convertendo a variável gols de string para inteiro diretamente no input().
#     total_gols += gols
# print(f"O total de gols do Brasil nos 3 jogos foi: {total_gols}")

# 8 - /---------------------------- Exemplo com for, if e inputs ---------------------------- /

total_gols: int = 0

for jogo in range(1, 4): 
    gols: int = int(input(f"Quantos gols o Brasil fez no jogo {jogo}?: "))

    total_gols += gols

    if gols == 0:
        print(f"O Brasil não marcou nenhum gol no jogo {jogo}.\n")
    elif gols == 1:
        print(f"O Brasil marcou 1 gol no jogo {jogo}.\n")
    else:
        print(f"O Brasil marcou {gols} gols no jogo {jogo}.\n")
print(f"O total de gols do Brasil nos 3 jogos foi: {total_gols}")

media:float = total_gols / 3

# As duas maneiras de printar a {média} de gols do Brasil nos 3 jogos, formatando para 2 casas decimais, são:
# .2f -> Formata a média para 2 casas decimais.
# round(media, 2) -> Arredonda a média para 2 casas decimais.

print(f"A média de gols do Brasil nos 3 jogos foi: {media:.2f}") # Formatando a média para 2 casas decimais.
print(f"A média de gols do Brasil nos 3 jogos foi: {round(media, 2)}") # Formatando a média para 2 casas decimais utilizando a função round().



