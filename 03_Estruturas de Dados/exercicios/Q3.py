"""
Exercício 3 — Seleções Classificadas

Durante a fase de grupos, várias seleções foram sendo classificadas.
Peça ao usuário para informar o nome de 8 seleções.
Armazene essas seleções em um set.

Ao final:

Exiba todas as seleções classificadas.
Informe quantas seleções diferentes foram cadastradas.
Depois pergunte ao usuário o nome de uma seleção e informe se ela está classificada utilizando o operador in.

Desafio: explique por que, mesmo digitando uma seleção repetida, ela aparece apenas uma vez no conjunto.
"""


selecoes_cadastradas = set()   # conjunto vazio

for selecao in range(1, 9):
    nome = input(f"Insira o nome da seleção {selecao}: ")
    selecoes_cadastradas.add(nome)

# Exibe todas as classificadas
print("\nSeleções classificadas:", selecoes_cadastradas)

# Quantas diferentes foram cadastradas
print(f"Total de seleções diferentes: {len(selecoes_cadastradas)}")

# Pergunta se uma seleção está classificada
procurada = input("\nDigite o nome de uma seleção para verificar: ")
if procurada in selecoes_cadastradas:
    print(f"{procurada} está classificada!")
else:
    print(f"{procurada} não está classificada.")

 