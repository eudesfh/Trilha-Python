# Exercício 8 – Contando gols

# Crie uma variável: gols = 0

# Depois, utilize um for para simular 5 oportunidades de gol.

# A cada repetição, acrescente 1 à variável gols e mostre a quantidade atual.

# O resultado deve seguir esta ideia:


# Gol! Total: 1
# Gol! Total: 2
# Gol! Total: 3
# ...

# Ao final, mostre a quantidade total de gols.


gols = 0

for i in range(5):
    gols = gols + 1
    print("Gol! Total:", gols)

print("Total de gols:", gols)