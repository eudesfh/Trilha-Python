
l1 = [1, 2, 3, 4, 5, 6, 7]
# for item in l1:
#     print(item)
# print()
l2 = ["Júnior","Caio","Thiago", "Rodrigo"]
# for item in l2:
#     print(item)

# E se criassemos uma função para fazer um procedimento que se repete?

# def imprimir_itens(lista):
#     for item in lista:
#         print(item)

# imprimir_itens(l1)
# imprimir_itens(l2)

# ================== Exemplo 02 ====================
def mostrar_inicio_processamento(numero_pedido: int) -> None: # None pelo simples fato de que não era retornar nada.
    print("Iniciando processamento do pedido #{numero_pedido}...")


# ================== Exemplo 03 ====================
# ====================== 1. Função com ~RETURN~ =======================
# ====================== Função V1 sem Type Hint ========================
def calcular_total(preco, qtde, desconto): 
    # Atenção: Toda função precisa ser escrita na ordem de execução... não tem como eu ter primeiro o total antes de calcular as variáveis que vão criar o total.
    subtotal = preco * qtde
    valor_desconto = subtotal * desconto
    total = subtotal - valor_desconto
    return total
valor_final = calcular_total(89.90, 3, 0.1)
print(f"O valor final do pedido é de: {valor_final:.2f}")

# Outra coisa que podemos fazer, é utilizar o type hint, definindo os tipos dos valores.
# Lembrando que o type hint é apenas pra dar uma dica, caso eu não defina os tipos, o código ainda irá rodar normal
# ===================== Função V2 com Type Hint ========================
def calcular_total(preco: float, qtde: int, desconto: float): 
    # Atenção: Toda função precisa ser escrita na ordem de execução... não tem como eu ter primeiro o total antes de calcular as variáveis que vão criar o total.
    subtotal = preco * qtde
    valor_desconto = subtotal * desconto
    total = subtotal - valor_desconto
    return total
valor_final = calcular_total(89.90, 3, 0.1)
print(f"O valor final do pedido é de: {valor_final:.2f}")

# ===================== Função V3 com Type Hint organizado e com definição de resultado após as variáveis ========================
def calcular_total(preco: float, 
                   qtde: int, 
                   desconto: float
                   ) -> float: # aqui podemos definir também oq a função vai retornar, que é um valor decimal = float.
    subtotal = preco * qtde
    valor_desconto = subtotal * desconto
    total = subtotal - valor_desconto
    return total
valor_final = calcular_total(89.90, 3, 0.1)
print(f"O valor final do pedido é de: {valor_final:.2f}")

# ===================== Função V4 com DocString - Função Documentada ========================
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
valor_final = calcular_total(89.90, 3, 0.1)
print(f"O valor final do pedido é de: {valor_final:.2f}")

# Visualizando a documentação da nossa função.
# help(calcular_total) # o help irá mostrar as instruções definidas na função.

# ====================== 2. Função sem ~RETURN~ =======================
# Contexto: Nem sempre iremos precisar de uma função que retorne, há casos em que é permitido criar funções sem RETURN.
# ================== Exemplo 04 ====================

def registrar_processamento(numero_pedido: int, valor: float) -> None: 
    """
    Exibe uma confirmação do processamento de um pedido.

    Args:
        numero_pedido: Identificador do pedido (id).
        valor: Valor final do produto.
    """
    print(f"Pedido #{numero_pedido} processado com o valor de R$ {valor:.2f}")


# Agora vamos colocar os 3 fluxos dos exemplos para trabalharem juntos.






