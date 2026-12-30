import math
import sympy as sp
import matplotlib.pyplot as plt


def menu():
    print("\n===== MENU DE EQUAÇÕES DIFERENCIAIS =====")
    print("1 - Resolver EDO de 1ª ordem (simbólica)")
    print("2 - Resolver EDO de 2ª ordem (simbólica)")
    print("3 - Resolver EDO de 3ª ordem (simbólica)")
    print("4 - Resolver EDO de 4ª ordem (simbólica)")
    print("5 - Método de Runge-Kutta 1ª ordem (Euler)")
    print("6 - Método de Runge-Kutta 2ª ordem (Euler Modificado)")
    print("7 - Método de Runge-Kutta 3ª ordem")
    print("8 - Método de Runge-Kutta 4ª ordem")
    print("0 - Sair")
    return input("Escolha uma opção: ")


def edo_simbolica(ordem):
    x = sp.symbols('x')
    y = sp.Function('y')
    print(f"\nExemplo para {ordem}ª ordem: y(x).diff(x, {ordem}) + y(x)")
    try:
        f_input = input(f"Digite a expressão da equação igualada a zero (ex: y(x).diff(x,{ordem}) - y(x)): ")
        f = eval(f_input)
        edo = sp.Eq(f, 0)
        sol = sp.dsolve(edo, y(x))
        print("\nSolução geral:")
        print(sol)
    except Exception as e:
        print(f"Erro ao interpretar a equação. Detalhes: {e}")


def runge_kutta(func_input, x0, y0, h, xn, ordem):
    if h <= 0 or xn < x0:
        raise ValueError("O passo h deve ser positivo e xn deve ser maior ou igual a x0.")

    ambiente = {
        "math": math,
        "exp": math.exp,
        "sin": math.sin,
        "cos": math.cos,
        "tan": math.tan,
        "log": math.log,
        "sqrt": math.sqrt,
        "pi": math.pi,
        "e": math.e,
    }

    def f(x, y):
        return eval(func_input, {"__builtins__": None}, {**ambiente, "x": x, "y": y})

    x_vals = [x0]
    y_vals = [y0]
    n = int(round((xn - x0) / h))

    for _ in range(n):
        if ordem == 1:
            y0 = y0 + h * f(x0, y0)
        elif ordem == 2:
            k1 = h * f(x0, y0)
            k2 = h * f(x0 + h, y0 + k1)
            y0 = y0 + 0.5 * (k1 + k2)
        elif ordem == 3:
            k1 = h * f(x0, y0)
            k2 = h * f(x0 + h / 2, y0 + k1 / 2)
            k3 = h * f(x0 + h, y0 - k1 + 2 * k2)
            y0 = y0 + (1 / 6) * (k1 + 4 * k2 + k3)
        elif ordem == 4:
            k1 = h * f(x0, y0)
            k2 = h * f(x0 + h / 2, y0 + k1 / 2)
            k3 = h * f(x0 + h / 2, y0 + k2 / 2)
            k4 = h * f(x0 + h, y0 + k3)
            y0 = y0 + (1 / 6) * (k1 + 2 * k2 + 2 * k3 + k4)

        x0 += h
        x_vals.append(x0)
        y_vals.append(y0)

    return x_vals, y_vals


def executar_runge_kutta(ordem):
    nomes = {
        1: "Runge-Kutta 1ª ordem (Euler)",
        2: "Runge-Kutta 2ª ordem (Euler Modificado)",
        3: "Runge-Kutta 3ª ordem",
        4: "Runge-Kutta 4ª ordem",
    }
    print(f"\n--- {nomes[ordem]} ---")
    try:
        func_input = input("Digite a função f(x, y): ")
        x0 = float(input("x0: "))
        y0 = float(input("y0: "))
        h = float(input("Passo h: "))
        xn = float(input("Valor final de x (xn): "))

        x_vals, y_vals = runge_kutta(func_input, x0, y0, h, xn, ordem)

        print("\nValores calculados:")
        for xi, yi in zip(x_vals, y_vals):
            print(f"x = {xi:.4f}, y = {yi:.4f}")

        print("\nAgora vamos comparar com a solução exata.")
        sol_exata_expr = input("Digite a expressão da solução exata y(x) (ex: exp(x) + x + 1): ")

        def solucao_exata(x):
            return eval(
                sol_exata_expr,
                {"__builtins__": None},
                {
                    "x": x,
                    "math": math,
                    "exp": math.exp,
                    "sin": math.sin,
                    "cos": math.cos,
                    "tan": math.tan,
                    "log": math.log,
                    "sqrt": math.sqrt,
                    "pi": math.pi,
                    "e": math.e,
                },
            )

        pontos_erro = input("Digite os valores de x para calcular o erro (separados por vírgula, ex: 0.5,1.0): ")
        pontos = [float(v.strip()) for v in pontos_erro.split(",") if v.strip()]

        print("\n--- Comparação com a Solução Exata ---")
        for x_busca in pontos:
            idx = next((i for i, xi in enumerate(x_vals) if math.isclose(xi, x_busca, abs_tol=1e-9)), None)
            if idx is not None:
                y_aprox = y_vals[idx]
                y_real = solucao_exata(x_busca)
                erro = abs(y_real - y_aprox)
                print(f"x = {x_busca:.2f} | Aproximado: {y_aprox:.6f} | Exato: {y_real:.6f} | Erro: {erro:.6f}")
            else:
                print(f"x = {x_busca:.2f} não encontrado. Use um h compatível.")

        plt.plot(x_vals, y_vals, marker='o', label='Aproximado')
        plt.plot(x_vals, [solucao_exata(xi) for xi in x_vals], linestyle='--', label='Exato')
        plt.title(nomes[ordem])
        plt.xlabel("x")
        plt.ylabel("y")
        plt.grid(True)
        plt.legend()
        plt.show()

    except Exception as e:
        print(f"Erro: {e}")


def main():
    while True:
        opcao = menu()
        if opcao == '1':
            edo_simbolica(1)
        elif opcao == '2':
            edo_simbolica(2)
        elif opcao == '3':
            edo_simbolica(3)
        elif opcao == '4':
            edo_simbolica(4)
        elif opcao == '5':
            executar_runge_kutta(1)
        elif opcao == '6':
            executar_runge_kutta(2)
        elif opcao == '7':
            executar_runge_kutta(3)
        elif opcao == '8':
            executar_runge_kutta(4)
        elif opcao == '0':
            print("Encerrando o programa.")
            break
        else:
            print("Opção inválida.")


if __name__ == "__main__":
    main()
