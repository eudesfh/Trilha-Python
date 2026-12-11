
# -------------------------------- listas ---------------------------------
lista = [10, 20, 30, 40] # os elementos dentro da lista seguem a ordem conforme foi definida, a lista em si não faz a ordenação dos elementos por natureza.
# cada elemento da lista possui um index, com o index é possível escolher e manipular esse elemento.
# vale lembrar que por padrão, na maioria das linguagem, o primeiro elemento é dado como 0. 0 = 10, 1 = 20, 2 = 30, 3= 40.
# Na teoria, é 0 à 3 são 4 index's
# ex.:
print("o primeiro número da lista é: ", lista[0]) # irá me retornar o primeiro item da lista que é o 10
# caso eu queira acessar o último elemento, devo escrever então da seguinte forma.
print("o último número da lista é: ", lista[-1]) # irá me retornar o último item da lista que é o 40
# lembrando que nas listas, eu consigo realizar ações como append, delete e etc...

# -------------------------------- tuplas ---------------------------------
x = (10, 20, 30, 40) # as tuplas são imutáveis
y = 10, 20, 30, 40 # desta forma também é uma tupla por natureza
print(type(x))
print(type(y))

# -------------------------------- sets ---------------------------------
set_01 = {10, 5, 10, 8} # ele armazena elementos sem repetição, e ele também não garante ordem.
print(set_01)
# veja que no print, eu não recebi algo como {10, 5, 10, 8} e sim {10, 5, 8}
# ele não traz valores duplicados, ao contrário, ele exclui esses valores duplicados.

# -------------------------------- dicionários ---------------------------------
# a estrutura é construída com chave e valor, onde chave é imutável e valor pode ser qualquer um.
# ex.:

data = {
    "nome": "eudes",
    "idade": 36,
    "altura": 1.86
}
print(data)
print(type(data))


# Quando usar?

# ┌─────────────┬──────────────┬─────────────────┬──────────────┬──────────────────────────────────┐
# │ Estrutura   │ Mantém Ordem │ Aceita Repetidos│ Pode Alterar │ Quando usar                      │
# ├─────────────┼──────────────┼─────────────────┼──────────────┼──────────────────────────────────┤
# │ Lista       │ Sim          │ Sim             │ Sim          │ Coleção ordenada que muda        │
# │ Tupla       │ Sim          │ Sim             │ Não          │ Coleção ordenada que não muda    │
# │ Set         │ Não          │ Não             │ Sim          │ Coleção sem repetidos            │
# │ Dicionário  │ Sim          │ Chaves: Não     │ Sim          │ Pares chave -> valor             │
# └─────────────┴──────────────┴─────────────────┴──────────────┴──────────────────────────────────┘

