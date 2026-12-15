

def mostrar_inicio_processamento(numero_pedido: int) -> None: # None pelo simples fato de que não era retornar nada.
    """
    Mostra na tela o início do processamento de um pedido.
    """
    print(f"Iniciando processamento do pedido #{numero_pedido}...")

def calcular_total(preco: float, 
                   qtde: int, 
                   desconto: float
                   ) -> float: # aqui podemos definir também oq a função vai retornar, que é um valor decimal = float.
    """
    Calcula o valor final de um item após aplicar o desconto.
    Args:
        preco: Preço unitário do produto.
        qtde: Quantidade comprada.
        desconto: Percentual de desconto em formato decimal.
    Returns:
        Valor final da compra.
    """
    subtotal = preco * qtde
    valor_desconto = subtotal * desconto
    total = subtotal - valor_desconto

    return total

def registrar_processamento(numero_pedido: int, valor: float) -> None: 
    """
    Exibe uma confirmação do processamento de um pedido.

    Args:
        numero_pedido: Identificador do pedido (id).
        valor: Valor final do produto.
    """
    print(f"Pedido #{numero_pedido} processado com o valor de R$ {valor:.2f}")

# Variável para armazenar o número do pedido
numero_pedido: int = 1058

# 1. Chamando a primeira função de mostrar o início de processamento
mostrar_inicio_processamento(numero_pedido)

# 2. Criando uma variável pra chamar a segunda função
valor_final = calcular_total(
    preco=89.90,
    qtde=3,
    desconto=0.10
    )
# 3. Terceira função de registro de do pedido
registrar_processamento(numero_pedido, valor_final)