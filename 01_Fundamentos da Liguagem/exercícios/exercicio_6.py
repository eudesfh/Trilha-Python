# Exercício 6 – Posição do jogador

# Utilizando o input(), peça ao usuário para informar a posição de um jogador. As opções esperadas são:

# goleiro
# defesa
# meio
# ataque
# Armazene a resposta em uma variável chamada posicao.

# Depois, utilize match case para verificar a posição informada e mostrar uma mensagem correspondente à função daquele jogador em campo.

# Por exemplo: Digite a posição do jogador: ataque

# Saída esperada: Responsável principalmente pela criação e finalização das jogadas ofensivas.

# Crie também um caso para quando o usuário digitar uma posição diferente das opções esperadas. Nesse caso, mostre: Posição inválida.


posicao = input("Digite a posição do jogador: ")

match posicao:
    case "goleiro":
        print("Responsável por defender o gol e evitar que a bola entre.")
    case "defesa":
        print("Responsável por proteger a defesa e impedir o avanço dos adversários.")
    case "meio":
        print("Responsável por ligar a defesa ao ataque e controlar o meio-campo.")
    case "ataque":
        print("Responsável principalmente pela criação e finalização das jogadas ofensivas.")
    case _:
        print("Posição inválida.")