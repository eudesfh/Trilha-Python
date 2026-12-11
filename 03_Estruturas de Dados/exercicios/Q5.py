"""
Exercício 5 — Ranking de Artilheiros

Crie uma lista de dicionários para armazenar informações de jogadores.

O programa deverá perguntar quantos jogadores o usuário deseja cadastrar.

Para cada jogador, solicite:

Nome
Seleção
Quantidade de gols

Cada jogador deverá ser armazenado como um dicionário dentro da lista.

Ao final:

Exiba todos os jogadores cadastrados.
Informe qual jogador marcou mais gols.
Informe a média de gols dos jogadores cadastrados.

Desafio: utilize try/except para validar a quantidade de gols informada pelo usuário.
"""


qtde_jogadores = int(input("Quantos jogadores você quer cadastrar? "))
jogadores = []
for players in range(1, qtde_jogadores + 1):
    print(f"\n--- Jogador {players} ---")
    nome_jogador = input("Nome: ")
    selecao_jogador = input("Seleção: ")

    while True: # Usei o while True para insistir até o usuário digitar um número válido.
        try:
            qtde_gols = int(input("Quantidade de gols: "))
            break                       # só sai quando deu certo
        except ValueError:
            print("Valor inválido! Digite um número inteiro.")
    data_players = {
        "nome": jogadores,
        "selecao": selecao_jogador,
        "qtde_gols": qtde_gols
    }
    jogadores.append(data_players)
    print(jogadores)

# --- Exibir todos ---
print("\n=== Jogadores cadastrados ===")
for jogador in jogadores:
    print(f"{jogador['nome']} ({jogador['selecao']}) - {jogador['qtde_gols']} gol(s)")

# --- Artilheiro (quem marcou mais) ---
artilheiro = jogadores[0]
for jogador in jogadores:
    if jogador["qtde_gols"] > artilheiro["qtde_gols"]:
        artilheiro = jogador
print(f"\nArtilheiro: {artilheiro['nome']} com {artilheiro['qtde_gols']} gol(s)!")

# --- Média de gols ---
total_gols = 0
for jogador in jogadores:
    total_gols += jogador["qtde_gols"]
media = total_gols / len(jogadores)
print(f"Média de gols: {media:.1f}")

