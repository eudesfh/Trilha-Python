# Exercício 3
# Considere:
pontos = 7
vitorias = 2
saldo_gols = 4

# Crie expressões que respondam às seguintes perguntas:

# A seleção possui mais de 5 pontos?
# A seleção possui exatamente 3 vitórias?
# O saldo de gols é maior ou igual a 0?
# A seleção possui mais de 5 pontos e saldo de gols positivo?
# A seleção possui 3 vitórias ou mais de 6 pontos?

print("Mais de 5 pontos:", pontos > 5)
print("Exatamente 3 vitórias:", vitorias == 3)
print("Saldo maior ou igual a 0:", saldo_gols >= 0)
print("Mais de 5 pontos e saldo positivo:", pontos > 5 and saldo_gols > 0)
print("3 vitórias ou mais de 6 pontos:", vitorias == 3 or pontos > 6)