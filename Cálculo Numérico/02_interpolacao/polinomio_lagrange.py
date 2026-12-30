def lagrange_interpol(x, y, xp):
    n = len(x)
    yp = 0.0

    for i in range(n):
        li = 1.0
        for j in range(n):
            if i != j:
                li *= (xp - x[j]) / (x[i] - x[j])
        yp += y[i] * li

    return yp


def main():
    n = int(input("Digite o número de pontos (n): "))

    x_vals = []
    y_vals = []

    print("Digite os pares (x, y):")
    for i in range(n):
        x = float(input(f"x[{i}] = "))
        y = float(input(f"y[{i}] = "))
        x_vals.append(x)
        y_vals.append(y)

    x_interp = float(input("Digite o valor de x para interpolar: "))
    resultado = lagrange_interpol(x_vals, y_vals, x_interp)
    print(f"\nO valor interpolado em x = {x_interp} é {resultado:.6f}")


if __name__ == "__main__":
    main()
