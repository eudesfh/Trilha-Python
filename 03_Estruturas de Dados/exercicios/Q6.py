"""
Desafio Final — Sistema da Copa do Mundo

Desenvolva um programa para cadastrar partidas da Copa do Mundo.

O programa deverá permanecer em execução até que o usuário decida encerrá-lo.

Para cada partida, solicite:

Seleção mandante
Seleção visitante
Gols da seleção mandante
Gols da seleção visitante

Cada partida deverá ser armazenada em um dicionário, e todos os dicionários deverão ser armazenados em uma lista.

Ao finalizar o cadastro, exiba:

A quantidade de partidas cadastradas.
Todas as partidas registradas.
Quantas partidas terminaram empatadas.
A partida com o maior número total de gols.
A média de gols por partida.

Requisitos:

Utilize listas e dicionários.
Utilize while para controlar o cadastro.
Utilize for para percorrer as partidas.
Utilize if, elif e else para identificar o resultado de cada jogo.
Utilize try/except para validar os gols informados.
Utilize len() para calcular a quantidade de partidas cadastradas.
"""

menu = {
    1: "Cadastrar",
    2: "Encerrar"
}
partidas = []
while True:
    # 1) mostra o menu
    for chave, valor in menu.items():
        print(f"{chave}: {valor}")
    # 2) pergunta a escolha (dentro do laço, toda volta)
    escolha = int(input("O que você quer fazer?: "))
    # 3) age conforme a escolha
    if escolha == 1:
        mandante = input("Nome da seleção mandante: ")
        visitante = input("Nome da seleção visitante: ")
        while True:
            try:
                gols_mandante = int(input("Gols do mandante: "))
                gols_visitante = int(input("Gols do visitante: "))
                break
            except ValueError:
                print("Digite um número inteiro.")
        partida = {
            "mandante": mandante,
            "visitante": visitante,
            "gols_mandante": gols_mandante,
            "gols_visitante": gols_visitante
        }
        partidas.append(partida)
        print("Partida cadastrada!")
    elif escolha == 2:
        print("Encerrando...")
        break
    else:
        print("Opção inválida! Escolha 1 ou 2.")

# ===== Relatórios (depois do while) =====

# Proteção: se nada foi cadastrado, nem tenta calcular
if len(partidas) == 0:
    print("Nenhuma partida cadastrada.")
else:
    # 1) Quantidade de partidas
    print(f"\nPartidas cadastradas: {len(partidas)}")

    # 2) Todas as partidas + contagem de empates
    empates = 0
    print("\n--- Partidas ---")
    for partida in partidas:
        gm = partida["gols_mandante"]
        gv = partida["gols_visitante"]
        print(f"{partida['mandante']} {gm} x {gv} {partida['visitante']}")

        if gm == gv:
            empates += 1

    # 3) Quantas terminaram empatadas
    print(f"\nPartidas empatadas: {empates}")

    # 4) Partida com maior número total de gols
    partida_mais_gols = partidas[0]
    for partida in partidas:
        total_atual = partida["gols_mandante"] + partida["gols_visitante"]
        total_maior = partida_mais_gols["gols_mandante"] + partida_mais_gols["gols_visitante"]
        if total_atual > total_maior:
            partida_mais_gols = partida

    total = partida_mais_gols["gols_mandante"] + partida_mais_gols["gols_visitante"]
    print(f"\nPartida com mais gols: "
          f"{partida_mais_gols['mandante']} x {partida_mais_gols['visitante']} "
          f"({total} gols)")

    # 5) Média de gols por partida
    total_gols = 0
    for partida in partidas:
        total_gols += partida["gols_mandante"] + partida["gols_visitante"]
    media = total_gols / len(partidas)
    print(f"Média de gols por partida: {media:.1f}")