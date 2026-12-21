# Exercício 6 – Convertendo temperatura

# Crie uma função chamada converter_celsius_para_fahrenheit().

# A função deve receber uma temperatura em Celsius e retornar o valor convertido para Fahrenheit. Use a fórmula:

# fahrenheit = (celsius * 9 / 5) + 32
# Depois, armazene o resultado em uma variável e imprima a temperatura convertida.

# Requisitos:

# Receba a temperatura por parâmetro.
# Utilize type hint float.
# A função deve retornar um float.
# Utilize return.
# Adicione uma docstring explicando a função.


def converter_celsius_para_fahrenheit(celsius: float) -> float:
    """
    Converte a temperatura da escala celsius para fahrenheit
    Args:
        celsius: temperatura desejada.
        (celsius * 9 / 5) + 32: base de cálculo para conversão.
    Returns:
        Temperatura celsius convertida em fahrenheit
    """
    fahrenheit = (celsius * 9 / 5 ) + 32
    return fahrenheit

temperatura = converter_celsius_para_fahrenheit(40)   # guardo
print(f"A temperatura convertida é: {temperatura} °F")  # mostro
