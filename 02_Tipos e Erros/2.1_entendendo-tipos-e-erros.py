# O código abaixo demonstra a conversão de tipos de dados em Python utilizando Type(). 
# Inicialmente, a variável `gols_brasil` é uma string que representa o número de gols do Brasil, 
# enquanto `gols_extras` é um inteiro representando gols adicionais. 
# O código converte a string para um inteiro antes de somar os valores e exibe o tipo de cada variável.

gols_brasil = "3"
gols_extras = 1


print("O tipo de gols_brasil é: ", type(gols_brasil))
print("O tipo de gols_extras é: ", type(gols_extras))

total_gols = int(gols_brasil) + gols_extras

print("O tipo de total_gols é: ", type(total_gols))
print("Total de gols:", total_gols)


# utilizando o isinstance() podemos ter o resultado de uma verificação de tipo, retornando True ou False.

gols = "3"

print(isinstance(gols, int))

if isinstance(gols, int):
    print("A variável gols é do tipo inteiro.")
else:
    print("A variável gols não é do tipo inteiro.")

# Outras formas de declarar os tipos de variáveis:

time: str = "Brasil"
adversario: str = "Argentina"
gols: int = 3
classificado: bool = True

print(f"O time {time} fez {gols} gols contra o adversário {adversario}.")

print(type(time))
print(type(adversario))
print(type(gols))
print(type(classificado))   

if isinstance(gols, int):
    print("A variável gols pode ser usada em cálculos matemáticos.")
else:
    print("A variável gols não é um número inteiro e não pode ser usada em cálculos matemáticos.")

if classificado:
    print("O time está classificado!")
else:
    print("O time não está classificado.")

    
