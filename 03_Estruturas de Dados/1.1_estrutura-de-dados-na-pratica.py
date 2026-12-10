

# ===========================================
# ================= DADOS ===================
# ===========================================

'''
PARTIDA

Brasil x México

Titulares:
Alisson
Marquinhos
Gabriel Magalhães
Bruno Guimarães
Raphinha
Rodrygo
Vini Jr.

Gols:
Vini Jr.
Rodrygo
Vini Jr.

México marcou 1 gol.
'''

# ===========================================
# ================= LISTAS ==================
# ===========================================


# Criando lista com os jogadores
jogadores = [
    "Alisson",
    "Marquinhos",
    "Gabriel Magalhães",
    "Bruno Guimarães",
    "Raphinha",
    "Rodrygo",
    "Vini Jr.",
]

# print(jogadores) # todos os jogadores
# print(jogadores[0]) # primeiro jogadores
# print(jogadores[-1]) # último jogadores

# Adicionando "apendando" jogadores na lista
jogadores.append("Endrick")
# print(jogadores)

# # Modificando o jogador da posição [3] "Bruno Guimarães" para Neymar
# jogadores[3] = "Neymar"
# # print(jogadores)

# # Uma boa fica para visualizar os elementos da lista é utilizando o for
# # Se eu apenas printar a lista sem o for, o resultado fica da seguinte forma:
# # ['Alisson', 'Marquinhos', 'Gabriel Magalhães', 'Neymar', 'Raphinha', 'Rodrygo', 'Vini Jr.', 'Endrick']

# # print("Jogadores da Seleção Brasileira")
# # for jogador in jogadores:
# #     print(f" - {jogador}")

# # E se eu quisesse imprimir a posição do jogador com o seu index?
# # Eu precisaria utilizar o "enumerate"
# print("Jogadores da Seleção Brasileira")
# for indice, jogador in enumerate(jogadores):
#     print(f" - {jogador} | Posição: {indice}")

# ===========================================
# ================= TUPLAS ==================
# ===========================================

# Sitações em que não tem necessidade de modificar os dados, podemos utilizar tuplas.
# Imagine que queremos imprimir as informações do jogo do brasil e méxico, é algo que não vai mudar.

# partida = (
#     "Brasil",
#     "México",
#     "Estádio Central",
#     "20:00"
# )
# # print(partida)

# # Na tupla, veja que o resultado é semelhante ao da lista.
# # veja o output ('Brasil', 'México', 'Estádio Central', '20:00')
# # Como na lista, também podemos imprimir um elemento da tupla

# print(partida[0]) # output será Brasil que é o primeiro elemento da tupla

# E como deveríamos fazer caso quisessemos trabalhar com cada um desses elementos?
# A ideia é DESEMPACOTAR esses dados da seguinte forma:
# selecao = partida[0]
# adversario = partida[1]
# estadio = partida[2]
# horario = partida[3]

# # print(selecao, adversario, estadio, horario)

# # print bonitinho:
# print(f"{selecao} x {adversario}")
# print(f"Estádio: {estadio}")
# print(f"Horário: {horario}")

# Lista de autores de gols
# Nessa situação iremos utilizar uma lista, pois conforme o andamento da partida, o número de gols dos jogadores pode ir crescendo.

autores_gols = [
    "Vini Jr.",
    "Rodrygo",
    "Vini Jr."
]
# E se eu quisesse saber a quantidade de gols olhando para a lista de autores de gols?
# # Com o len(), conseguimos contar a quantidade de elementos com ele

# qtde_gols = len(autores_gols)
# print(qtde_gols)

# E se eu quiser saber apenas quantos jogadores fizeram gols, e não o número de gols?
# Lembre-se que a colegação "Set", diferente da lista e da tupla, tem essa característa de não armazenar números repetidos.

# jogadores_que_marcaram_gols = set(autores_gols) # Veja que convertermos a nossa lista "autores_gols" em um set
# print(jogadores_que_marcaram_gols)
# # Veja que no output ele trouxe apenas dois jogadores "Vini Jr. e Rodrygo"

# qtde_jogadores_marcaram_gols = len(jogadores_que_marcaram_gols)
# print(qtde_jogadores_marcaram_gols)
# # Aqui ele vai trazer a quantidade de jogadores em número. "2"

# E se eu quiser saber quantos gols cada jogador marcou?
gols_por_jogador = {
    "Vini Jr.": 2,
    "Rodrygo": 1
}
# Diferente da lista e dicionário, para acessar um valor utilizaremos o nome da chave.
print(gols_por_jogador["Vini Jr."])
# Mas assim fica muito manual, né?

# Uma maneira de automatizar isso, é adicionar a chave que vai ser o nome do jogador e adicionar a quantidade de gols que ele fez no valor
# for, if e dicionário
# for = (iterar sobre a lista)
# if = (condições)
# armazenar dados

gols_por_jogador_melhorado = {}

for jogador in autores_gols: # autores_gols é a nossa variável que contém uma lista
    if jogador in gols_por_jogador_melhorado:
        gols_por_jogador_melhorado[jogador] += 1
    else:
        gols_por_jogador_melhorado[jogador] = 1
print(gols_por_jogador_melhorado)

# Da mesma forma que percorremos a nossa lista, podemos também percorrer o dicionário.
# for jogador in gols_por_jogador_melhorado:
#     print(jogador)
# Mas veja que no exemplo acima, ele só trouxe como saída a chave do dicionario "Vini Jr. e Rodrygo"

# Para que possamos visualizar o nosso dicionário como um todo, podemos utilizar algumas funções como o .items(), .keys(), .values()
for jogador in gols_por_jogador_melhorado.items():
    print(jogador)
# Aqui ele irá retornar a chave e o valor é um formato de tupla(), mas não é isso que queremos:
# OUTPUT:
# ('Vini Jr.', 2)
# ('Rodrygo', 1)

# Queremos a informação separadas, devemos fazer então da seguinte forma:
# o for servirá para "DESEMPACOTAR" e o items() para pegar os itens.
for jogador, gols in gols_por_jogador_melhorado.items():
    print(f"{jogador}: {gols} gols(s)")
# Veja que desta forma, utilizando o items() temos o seguinte OUTPUT:
# Vini Jr.: 2 gols(s)
# Rodrygo: 1 gols(s)

print(gols_por_jogador_melhorado.items()) # chaves e valores
print(gols_por_jogador_melhorado.keys()) # chaves
print(gols_por_jogador_melhorado.values()) # valores


