# Exercício 5 – Processando um pedido

# Você precisa criar duas funções para representar uma pequena parte de um sistema de pedidos.

# A primeira função deve se chamar calcular_valor_final(). Ela deve receber:

# preço unitário;
# quantidade;
# desconto em formato decimal.
# Por exemplo, 0.10 representa 10% de desconto. A função deve calcular e retornar o valor final do pedido após o desconto.

# Depois, crie uma segunda função chamada exibir_resumo_pedido(). Ela deve receber:

# número do pedido;
# valor final.
# E exibir uma mensagem como:

# Pedido #1025 finalizado. Total: R$ 270.00
# Requisitos:

# As duas funções devem possuir type hints.
# calcular_valor_final() deve retornar um float.
# exibir_resumo_pedido() deve retornar None.
# As duas funções devem possuir docstrings.
# O valor retornado por calcular_valor_final() deve ser passado como argumento para exibir_resumo_pedido().
# Não faça o cálculo diretamente fora da função.





def calcular_valor_final(preco: float, qtde: int, desconto: float) -> float:
    """
    Calcula o valor final de um pedido após aplicar o desconto.
    Args:
        preco: preço unitário do produto.
        qtde: quantidade comprada.
        desconto: desconto em decimal (ex.: 0.10 = 10%).
    Returns:
        O valor total já com o desconto aplicado.
    """
    subtotal = preco * qtde
    valor_desconto = subtotal * desconto
    total = subtotal - valor_desconto
    return total
calcular_valor_final(150, 2, 0.10)

def exibir_resumo_pedido(numero_pedido: int, valor_final: float) -> None:
    """
    Exibe o resumo do pedido.
    Args:
        numero_pedido: identificador do pedido.
        valor_final: valor total já calculado.
    Returns:
        None (apenas exibe a mensagem).
    """
    print(f"Pedido #{numero_pedido} finalizado. Total: R$ {valor_final:.2f}")

numero_pedido = 1025
total = calcular_valor_final(
    preco=150, 
    qtde=2, 
    desconto=0.10
    )
exibir_resumo_pedido(numero_pedido, total)