from math import factorial


def diferencas_finitas(y):
    n = len(y)
    tabela = [y.copy()]
    for i in range(1, n):
        nova_linha = []
        for j in range(n - i):
            nova_linha.append(tabela[i - 1][j + 1] - tabela[i - 1][j])
        tabela.append(nova_linha)
    return tabela


def gregory_newton_progressivo(x, y, xp):
    h = x[1] - x[0]
    u = (xp - x[0]) / h
    difs = diferencas_finitas(y)

    resultado = y[0]
    termo_u = 1.0

    for i in range(1, len(x)):
        termo_u *= (u - (i - 1))
        resultado += (termo_u * difs[i][0]) / factorial(i)

    return resultado, difs


def imprimir_tabela_diferencas(difs):
    print("\nTabela de Diferenças Finitas:")
    for i in range(len(difs)):
        linha = [f"{difs[i][j]:10.6f}" for j in range(len(difs[i]))]
        print("Δ" * i + "y: " + " ".join(linha))


def main():
    n = int(input("Digite o número de pontos (n): "))
    if n < 2:
        print("Erro: São necessários pelo menos 2 pontos.")
        return

    x_vals = []
    y_vals = []

    print("Digite os pares (x, y) com espaçamento uniforme em x:")
    for i in range(n):
        x = float(input(f"x[{i}] = "))
        y = float(input(f"y[{i}] = "))
        x_vals.append(x)
        y_vals.append(y)

    h = x_vals[1] - x_vals[0]
    uniforme = h != 0 and all(abs((x_vals[i + 1] - x_vals[i]) - h) < 1e-6 for i in range(n - 1))

    if not uniforme:
        print("Erro: Os valores de x não têm espaçamento uniforme.")
    else:
        x_interp = float(input("Digite o valor de x para interpolar: "))
        resultado, tabela = gregory_newton_progressivo(x_vals, y_vals, x_interp)

        imprimir_tabela_diferencas(tabela)
        print(f"\nValor interpolado em x = {x_interp:.4f} é: {resultado:.6f}")


if __name__ == "__main__":
    main()
