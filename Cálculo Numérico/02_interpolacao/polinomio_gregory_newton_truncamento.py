from math import exp, factorial


def diferencas_divididas(x, y):
    n = len(x)
    tabela = [y.copy()]
    for j in range(1, n):
        coluna = []
        for i in range(n - j):
            numerador = tabela[j - 1][i + 1] - tabela[j - 1][i]
            denominador = x[i + j] - x[i]
            coluna.append(numerador / denominador)
        tabela.append(coluna)
    return tabela


def newton_interpolacao(x, tabela, xp):
    n = len(x)
    resultado = tabela[0][0]
    termo = 1.0
    for i in range(1, n):
        termo *= (xp - x[i - 1])
        resultado += tabela[i][0] * termo
    return resultado


def erro_truncamento_exp3x(x_vals, x_interp):
    f3_max = 27 * exp(3 * max(x_vals))
    produto = 1.0
    for xi in x_vals:
        produto *= (x_interp - xi)

    erro = (f3_max / factorial(3)) * produto
    return erro


def main():
    n = int(input("Digite o número de pontos (mínimo 3): "))
    x_vals = []
    y_vals = []

    print("\nDigite os pares (x, y):")
    for i in range(n):
        x = float(input(f"x[{i}] = "))
        y = float(input(f"y[{i}] = "))
        x_vals.append(x)
        y_vals.append(y)

    x_interp = float(input("\nDigite o valor de x para interpolar: "))

    tabela = diferencas_divididas(x_vals, y_vals)
    resultado = newton_interpolacao(x_vals, tabela, x_interp)
    erro = erro_truncamento_exp3x(x_vals, x_interp)

    print(f"\ny = {resultado:.3f}")
    print(f"T({x_interp}) = {erro:.7f}")


if __name__ == "__main__":
    main()
