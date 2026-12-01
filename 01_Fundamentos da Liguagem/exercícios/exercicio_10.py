# Exercício 4 – Seleção classificada ou eliminada?

# Crie uma variável chamada pontos e atribua a ela uma quantidade de pontos.
# Depois, utilizando if e else, faça o programa mostrar: "Seleção classificada!"
# caso tenha 6 pontos ou mais.
# Caso contrário, mostre: "Seleção eliminada."
# Teste o programa alterando manualmente o valor da variável para verificar os dois caminhos.

gols = 0

for i in range(5):
    resultado = input("Resultado da cobrança: gol ou perdeu? ")

    if resultado == "gol":
        gols += 1
    elif resultado == "perdeu":
        print("Cobrança perdida.")
    else:
        print("Opção não reconhecida.")

# Avaliação final do desempenho
if gols >= 4:
    print("Ótimo desempenho nos pênaltis!")
elif gols >= 2:
    print("Desempenho regular nos pênaltis.")
else:
    print("Desempenho ruim nos pênaltis.")

print("Total de gols marcados:", gols)