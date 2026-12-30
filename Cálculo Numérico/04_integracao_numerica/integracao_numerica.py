import math
from sympy import symbols, integrate, sympify


def avaliar_funcao(func, x_val):
    global_vars = {"x": x_val, "math": math}
    try:
        return eval(func, {"__builtins__": None}, global_vars)
    except Exception as e:
        print(f"Erro na avaliação da função: {e}")
        return None


def trapezio_discreto_xy():
    print("\n--- Regra do Trapézio com dados em tabela ---")
    n = int(input("Digite o número de pontos (n >= 2): "))
    if n < 2:
        print("Número de pontos deve ser pelo menos 2.")
        return

    x = []
    y = []
    print("Digite os valores de x em ordem crescente:")
    for i in range(n):
        x.append(float(input(f"x[{i}]: ")))
    print("Digite os valores correspondentes de y = f(x):")
    for i in range(n):
        y.append(float(input(f"y[{i}]: ")))

    integral = 0.0
    for i in range(n - 1):
        h = x[i + 1] - x[i]
        integral += h * (y[i] + y[i + 1]) / 2

    print(f"\nResultado da integral pelo Trapézio com dados discretos: {integral:.6f}\n")


def simpson_1_3_discreto_xy():
    print("\n--- Regra de Simpson 1/3 com dados em tabela ---")
    n = int(input("Digite o número de pontos (n deve ser ímpar, pelo menos 3): "))
    if n < 3 or n % 2 == 0:
        print("Número de pontos inválido. Deve ser ímpar e pelo menos 3.")
        return

    x = []
    y = []
    print("Digite os valores de x em ordem crescente:")
    for i in range(n):
        x.append(float(input(f"x[{i}]: ")))
    print("Digite os valores correspondentes de y = f(x):")
    for i in range(n):
        y.append(float(input(f"y[{i}]: ")))

    h = (x[-1] - x[0]) / (n - 1)

    integral = y[0] + y[-1]
    for i in range(1, n - 1):
        if i % 2 == 0:
            integral += 2 * y[i]
        else:
            integral += 4 * y[i]
    integral *= h / 3

    print(f"\nResultado da integral pela Regra de Simpson 1/3 com dados discretos: {integral:.6f}\n")


def simpson_3_8_discreto_xy():
    print("\n--- Regra de Simpson 3/8 com dados em tabela ---")
    n = int(input("Digite o número de pontos (n deve ser múltiplo de 3 mais 1, ex: 4, 7, 10): "))
    if (n - 1) % 3 != 0 or n < 4:
        print("Número de pontos inválido. Deve ser 3k + 1 e pelo menos 4.")
        return

    x = []
    y = []
    print("Digite os valores de x em ordem crescente:")
    for i in range(n):
        x.append(float(input(f"x[{i}]: ")))
    print("Digite os valores correspondentes de y = f(x):")
    for i in range(n):
        y.append(float(input(f"y[{i}]: ")))

    h = (x[-1] - x[0]) / (n - 1)

    integral = y[0] + y[-1]
    for i in range(1, n - 1):
        if i % 3 == 0:
            integral += 2 * y[i]
        else:
            integral += 3 * y[i]

    integral *= 3 * h / 8

    print(f"\nResultado da integral pela Regra de Simpson 3/8 com dados discretos: {integral:.6f}\n")


def calcular_integral_analitica():
    print("\n--- Cálculo Analítico da Integral ---")
    expressao = input("Digite a função f(x): ")
    a = float(input("Limite inferior (a): "))
    b = float(input("Limite superior (b): "))

    x = symbols('x')
    try:
        funcao = sympify(expressao)
        integral_exata = integrate(funcao, (x, a, b))
        print(f"\nResultado exato da integral de {expressao} de {a} a {b}: {integral_exata.evalf():.6f}\n")
        return integral_exata.evalf()
    except Exception as e:
        print("\nErro ao calcular a integral simbolicamente:", e)
        return None


def newton_cotes(func, a, b, ordem):
    if ordem not in (1, 2, 3, 4):
        print("Ordem inválida para Newton-Cotes.")
        return None

    h = (b - a) / ordem
    x = [a + i * h for i in range(ordem + 1)]
    y = []
    for xi in x:
        yi = avaliar_funcao(func, xi)
        if yi is None:
            return None
        y.append(yi)

    if ordem == 1:
        resultado = h * (y[0] + y[1]) / 2
    elif ordem == 2:
        resultado = (h / 3) * (y[0] + 4 * y[1] + y[2])
    elif ordem == 3:
        resultado = (3 * h / 8) * (y[0] + 3 * y[1] + 3 * y[2] + y[3])
    else:
        resultado = (2 * h / 45) * (7 * y[0] + 32 * y[1] + 12 * y[2] + 32 * y[3] + 7 * y[4])

    print(f"\nResultado pelo Newton-Cotes ordem {ordem}: {resultado:.6f}\n")
    return resultado


def simpson_1_3_composta(func, a, b, n):
    if n <= 0 or n % 2 != 0:
        print("Número de subintervalos deve ser par e positivo para Simpson 1/3 composta.")
        return None
    h = (b - a) / n
    soma = 0.0
    for i in range(1, n):
        x_i = a + i * h
        f_x = avaliar_funcao(func, x_i)
        if f_x is None:
            return None

        if i % 2 == 0:
            soma += 2 * f_x
        else:
            soma += 4 * f_x

    f_a = avaliar_funcao(func, a)
    f_b = avaliar_funcao(func, b)
    if f_a is None or f_b is None:
        return None

    resultado = (h / 3) * (f_a + soma + f_b)
    print(f"\nResultado pela Regra de Simpson 1/3 composta: {resultado:.6f}\n")
    return resultado


def simpson_3_8_composta(func, a, b, n):
    if n <= 0 or n % 3 != 0:
        print("Número de subintervalos deve ser múltiplo de 3 e positivo para Simpson 3/8 composta.")
        return None
    h = (b - a) / n
    soma = 0.0
    for i in range(1, n):
        x_i = a + i * h
        f_x = avaliar_funcao(func, x_i)
        if f_x is None:
            return None

        if i % 3 == 0:
            soma += 2 * f_x
        else:
            soma += 3 * f_x

    f_a = avaliar_funcao(func, a)
    f_b = avaliar_funcao(func, b)
    if f_a is None or f_b is None:
        return None

    resultado = (3 * h / 8) * (f_a + soma + f_b)
    print(f"\nResultado pela Regra de Simpson 3/8 composta: {resultado:.6f}\n")
    return resultado


def trapezio_composta(func, a, b, n):
    if n <= 0:
        print("Número de subintervalos deve ser positivo.")
        return None
    h = (b - a) / n
    soma = 0.0
    for i in range(1, n):
        x_i = a + i * h
        f_x = avaliar_funcao(func, x_i)
        if f_x is None:
            return None
        soma += f_x

    f_a = avaliar_funcao(func, a)
    f_b = avaliar_funcao(func, b)
    if f_a is None or f_b is None:
        return None

    resultado = (h / 2) * (f_a + 2 * soma + f_b)
    print(f"\nResultado pela Regra do Trapézio composta: {resultado:.6f}\n")
    return resultado


def main():
    while True:
        print("\n--- MÉTODOS DE INTEGRAÇÃO NUMÉRICA ---")
        print("1 - Fórmulas de Newton-Cotes (ordem 1 a 4)")
        print("2 - Regra de 1/3 de Simpson")
        print("3 - Regra do Trapézio Composta")
        print("4 - Regra de 1/3 de Simpson Composta")
        print("5 - Regra de 3/8 de Simpson Composta")
        print("6 - Calcular Erro de Truncamento")
        print("7 - Regra do Trapézio com TABELA (x e y)")
        print("8 - Regra de 1/3 de Simpson com TABELA (x e y)")
        print("9 - Regra de 3/8 de Simpson com TABELA (x e y)")
        print("10 - Calcular Integral de forma exata (simbólica)")
        print("0 - Sair")

        opcao = input("Escolha uma opção: ")

        if opcao == '0':
            print("Encerrando o programa.")
            break
        elif opcao == '7':
            trapezio_discreto_xy()
        elif opcao == '8':
            simpson_1_3_discreto_xy()
        elif opcao == '9':
            simpson_3_8_discreto_xy()
        elif opcao == '10':
            calcular_integral_analitica()
        elif opcao == '6':
            func = input("Digite a função f(x) (exemplo: x**2 + x): ")
            a = float(input("Limite inferior (a): "))
            b = float(input("Limite superior (b): "))
            valor_exato = float(input("Digite o valor EXATO da integral (analítico): "))

            print("\nEscolha o método numérico:")
            print("1 - Newton-Cotes ordem 1")
            print("2 - Newton-Cotes ordem 2")
            print("3 - Newton-Cotes ordem 3")
            print("4 - Newton-Cotes ordem 4")
            print("5 - Simpson 1/3 composta")
            print("6 - Simpson 3/8 composta")
            print("7 - Trapézio composta")

            metodo = int(input("Digite o número do método: "))

            if metodo in [1, 2, 3, 4]:
                resultado = newton_cotes(func, a, b, metodo)
            elif metodo == 5:
                n = int(input("Digite um número PAR de subintervalos: "))
                resultado = simpson_1_3_composta(func, a, b, n)
            elif metodo == 6:
                n = int(input("Digite um número MÚLTIPLO DE 3 de subintervalos: "))
                resultado = simpson_3_8_composta(func, a, b, n)
            elif metodo == 7:
                n = int(input("Digite o número de subintervalos: "))
                resultado = trapezio_composta(func, a, b, n)
            else:
                print("Método inválido!")
                continue

            if resultado is not None:
                erro = abs(valor_exato - resultado)
                print(f"\nResultado numérico: {resultado}")
                print(f"Valor exato informado: {valor_exato}")
                print(f"Erro de truncamento: {erro}\n")
        elif opcao in ('1', '2', '3', '4', '5'):
            func = input("Digite a função f(x) (use math. para funções trigonométricas, etc): ")
            a = float(input("Limite inferior (a): "))
            b = float(input("Limite superior (b): "))

            if opcao == '1':
                ordem = int(input("Digite a ordem de Newton-Cotes (1 a 4): "))
                newton_cotes(func, a, b, ordem)
            elif opcao == '2':
                simpson_1_3_composta(func, a, b, 2)
            elif opcao == '3':
                n = int(input("Digite o número de subintervalos (n): "))
                trapezio_composta(func, a, b, n)
            elif opcao == '4':
                n = int(input("Digite um número PAR de subintervalos: "))
                simpson_1_3_composta(func, a, b, n)
            elif opcao == '5':
                n = int(input("Digite um número MÚLTIPLO DE 3 de subintervalos: "))
                simpson_3_8_composta(func, a, b, n)
        else:
            print("Opção inválida. Tente novamente.")


if __name__ == "__main__":
    main()
