def dispositivo_pratico_lagrange(x, y, xp):
    n = len(x)
    resultado = 0.0

    print("\nDispositivo Prático de Lagrange:")
    print(f"{'i':>2} {'x[i]':>10} {'y[i]':>10} {'L[i](xp)':>15}")

    for i in range(n):
        numerador = 1.0
        denominador = 1.0

        for j in range(n):
            if i != j:
                numerador *= (xp - x[j])
                denominador *= (x[i] - x[j])

        Li = numerador / denominador
        termo = y[i] * Li
        resultado += termo

        print(f"{i:2d} {x[i]:10.4f} {y[i]:10.4f} {Li:15.6f}")

    print(f"\nValor interpolado em x = {xp:.4f} é: {resultado:.6f}")
    return resultado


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
    dispositivo_pratico_lagrange(x_vals, y_vals, x_interp)


if __name__ == "__main__":
    main()
