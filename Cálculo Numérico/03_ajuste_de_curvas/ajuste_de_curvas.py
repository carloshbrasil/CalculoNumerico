import numpy as np
import matplotlib.pyplot as plt


def pedir_dados():
    n = int(input("Quantos pontos de dados você vai inserir? "))
    x = []
    y = []
    print("Digite os valores de x:")
    for i in range(n):
        x.append(float(input(f"x[{i + 1}]: ")))
    print("Digite os valores de y:")
    for i in range(n):
        y.append(float(input(f"y[{i + 1}]: ")))
    return np.array(x), np.array(y)


def regressao_linear_simples(x, y):
    x_media = np.mean(x)
    y_media = np.mean(y)

    numerador = np.sum((x - x_media) * (y - y_media))
    denominador = np.sum((x - x_media) ** 2)
    if denominador == 0:
        print("Erro: Os valores de x não podem ser todos iguais.")
        return

    a = numerador / denominador
    b = y_media - a * x_media

    print(f"Equação da reta: y = {a:.4f}x + {b:.4f}")

    y_pred = a * x + b
    plt.scatter(x, y, color='blue', label='Pontos originais')
    plt.plot(x, y_pred, color='red', label='Reta de regressão')
    plt.xlabel('x')
    plt.ylabel('y')
    plt.title('Regressão Linear Simples')
    plt.legend()
    plt.show()


def calculo_desvio(x, y):
    y_media = np.mean(y)
    desvio = np.sqrt(np.sum((y - y_media) ** 2) / len(y))
    print(f"Desvio padrão dos y: {desvio:.4f}")

    plt.scatter(x, y, color='green', label='Pontos de dados')
    plt.axhline(y_media, color='orange', linestyle='--', label=f'Média de y ({y_media:.2f})')
    plt.xlabel('x')
    plt.ylabel('y')
    plt.title('Cálculo de Desvio')
    plt.legend()
    plt.show()


def metodo_quadrados_minimos(x, y):
    n = len(x)
    x_media = np.mean(x)
    y_media = np.mean(y)

    numerador = np.sum((x - x_media) * (y - y_media))
    denominador = np.sum((x - x_media) ** 2)
    if denominador == 0:
        print("Erro: Os valores de x não podem ser todos iguais.")
        return

    a = numerador / denominador
    b = y_media - a * x_media

    y_pred = a * x + b
    erro = y - y_pred
    soma_quadrados_erro = np.sum(erro ** 2)

    ss_total = np.sum((y - y_media) ** 2)
    r2 = 1 - (soma_quadrados_erro / ss_total) if ss_total != 0 else 1.0

    if n > 2:
        variancia_residual = soma_quadrados_erro / (n - 2)
    else:
        variancia_residual = float('inf')

    print(f"Equação da reta (método dos mínimos quadrados): y = {a:.4f}x + {b:.4f}")
    print(f"Soma dos quadrados dos erros: {soma_quadrados_erro:.4f}")
    print(f"Coeficiente de determinação (R²): {r2:.4f}")
    print(f"Variância residual (σ²): {variancia_residual:.4f}")

    plt.scatter(x, y, color='purple', label='Pontos originais')
    plt.plot(x, y_pred, color='black', label='Ajuste - Mínimos Quadrados')
    plt.xlabel('x')
    plt.ylabel('y')
    plt.title('Método dos Quadrados Mínimos')
    plt.legend()
    plt.show()


def main():
    while True:
        print("\nMenu:")
        print("1. Regressão Linear Simples")
        print("2. Cálculo de Desvio")
        print("3. Método dos Quadrados Mínimos")
        print("0. Sair")
        opcao = input("Escolha uma opção: ")

        if opcao == "1":
            x, y = pedir_dados()
            regressao_linear_simples(x, y)
        elif opcao == "2":
            x, y = pedir_dados()
            calculo_desvio(x, y)
        elif opcao == "3":
            x, y = pedir_dados()
            metodo_quadrados_minimos(x, y)
        elif opcao == "0":
            print("Saindo do programa.")
            break
        else:
            print("Opção inválida. Tente novamente.")


if __name__ == "__main__":
    main()
