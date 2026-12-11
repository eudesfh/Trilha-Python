"""
Exercício 2 — Estatísticas da Partida

Crie um programa que solicite ao usuário as seguintes informações de uma partida:

Seleção mandante
Seleção visitante
Gols da seleção mandante
Gols da seleção visitante

Armazene essas informações em um dicionário.

Depois:

Exiba todas as informações utilizando um for com .items().
Informe qual seleção venceu a partida.
Caso os gols sejam iguais, informe que a partida terminou empatada.

Desafio: utilize try/except para garantir que a quantidade de gols seja um número inteiro válido.
"""
# Solicitação de input para usuário
mandante = input("Digite o nome da Selação mandante: ")
visitante = input("Digite o nome da Selação visitante: ")
try:
    gols_mandante = int(input("Digita a quantidade de gols do mandante: "))
    gols_visitante = int(input("Digita a quantidade de gols do visitante: "))
except ValueError:
    print("Digite um número inteiro")
# Adicionando em um dicionário
partida = {
    "mandante": mandante,
    "visitante": visitante,
    "gols_mandante": gols_mandante,
    "gols_visitante": gols_visitante
}
# Desempacotando
print("\n--- Dados da partida ---")
for chave, valor in partida.items():
    print(f"{chave}: {valor}")

print("\n--- Resultado ---")
if gols_mandante > gols_visitante:
    print(f"Opa! Temos um vencedor, hein? A selação {mandante} marcou {gols_mandante} em cima da {visitante}!")
elif gols_mandante < gols_visitante:
    print(f"Opa! Temos um vencedor, hein? A selação {visitante} marcou {gols_visitante} em cima da {mandante}!")
else:
    print(f"Parece que temos um empate, o jogo terminou com um placar de {gols_mandante} x {gols_visitante}")
