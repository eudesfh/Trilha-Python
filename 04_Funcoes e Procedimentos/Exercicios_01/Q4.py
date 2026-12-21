# Exercício 4 – Calculando a média de avaliações

# Uma plataforma armazena três avaliações dadas por usuários para um produto.

# Crie uma função chamada calcular_media_avaliacoes() que receba três notas e retorne a média entre elas.

# Depois, utilize o resultado retornado pela função para exibir a média das avaliações.

# Requisitos:

# Utilize parâmetros e argumentos.
# Adicione type hints.
# Utilize return.
# Adicione uma docstring explicando o que a função recebe e o que retorna.
# Guarde o resultado da função em uma variável antes de exibi-lo.


def calcular_media_avaliacoes(nota_1: float, nota_2: float, nota_3: float) -> float:
    """
    Calcula a média de três notas.
    Args:
        nota_1, nota_2, nota_3: as notas do aluno.
    Returns:
        A média final.
    """
    media_final = (nota_1 + nota_2 + nota_3) / 3
    return media_final


nota_1 = 8.5
nota_2 = 10
nota_3 = 7.8

saida = calcular_media_avaliacoes(nota_1, nota_2, nota_3)
print(f"A média final é de: {saida:.2f}")
