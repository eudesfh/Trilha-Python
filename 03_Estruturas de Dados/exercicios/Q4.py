"""
Exercício 4 — Menu do Álbum

Desenvolva um programa que simule um álbum de figurinhas.

Utilize uma lista para armazenar as figurinhas e exiba o seguinte menu:

1 - Adicionar figurinha
2 - Remover figurinha
3 - Buscar figurinha
4 - Mostrar álbum
5 - Encerrar

O menu deve permanecer sendo exibido até que o usuário escolha a opção 5.

Regras:

Ao adicionar, a figurinha deve ser inserida no final da lista.
Ao remover, informe caso a figurinha não exista.
Na busca, informe se a figurinha está ou não no álbum.
Ao mostrar o álbum, exiba todas as figurinhas utilizando um for.

Desafio: utilize if, elif, else e while.
"""


menu = {
    1: "Adicionar Figurinha",
    2: "Remover Figurinha",
    3: "Buscar Figurinha",
    4: "Mostrar Álbum",
    5: "Encerrar"
}

figurinhas = ["Neymar", "Vini Jr.", "Raphinha", "Paquetá", "Endrick"]

while True:
    for chave, valor in menu.items():
        print(f"{chave}: {valor}")

    escolha = int(input("Escolha uma opção do Menu digitando um número: "))

    if escolha == 1:
        add_fig = input("Digite o nome do jogador: ")
        if add_fig in figurinhas:
            print("Essa figurinha já existe no álbum.")
        else:
            figurinhas.append(add_fig)
            print(f"{add_fig} adicionada!")

    elif escolha == 2:
        del_fig = input("Digite o nome da figurinha que você quer deletar: ")
        if del_fig not in figurinhas:
            print("Essa figurinha não existe no álbum.")
        else:
            figurinhas.remove(del_fig)
            print(f"{del_fig} removida!")

    elif escolha == 3:
        busc_fig = input("Digite o nome da figurinha que você quer buscar: ")
        if busc_fig not in figurinhas:
            print("Essa figurinha não está no álbum.")
        else:
            print(f"{busc_fig} está no álbum!")

    elif escolha == 4:
        print("\n--- Álbum ---")
        for fig in figurinhas:        # o enunciado pede um for aqui
            print(f"- {fig}")

    elif escolha == 5:
        print("Encerrando...")
        break

    else:
        print("Opção inválida! Escolha de 1 a 5.")
    