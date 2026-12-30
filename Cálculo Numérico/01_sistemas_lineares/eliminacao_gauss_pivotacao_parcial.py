def gauss_com_pivotacao_parcial(matriz, n):
    for i in range(n):
        max_linha = i
        for k in range(i + 1, n):
            if abs(matriz[k][i]) > abs(matriz[max_linha][i]):
                max_linha = k
        matriz[i], matriz[max_linha] = matriz[max_linha], matriz[i]

        if matriz[i][i] == 0:
            raise ValueError("Pivô nulo encontrado; sistema singular ou sem solução única.")

        for k in range(i + 1, n):
            fator = matriz[k][i] / matriz[i][i]
            for j in range(i, n + 1):
                matriz[k][j] -= fator * matriz[i][j]

    x = [0.0 for _ in range(n)]
    for i in range(n - 1, -1, -1):
        soma = sum(matriz[i][j] * x[j] for j in range(i + 1, n))
        x[i] = (matriz[i][n] - soma) / matriz[i][i]
    return x


def main():
    n = int(input("Digite o número de variáveis: "))
    matriz = []
    print("Digite os coeficientes da matriz aumentada (inclua os termos independentes na última coluna):")
    for i in range(n):
        linha = list(map(float, input(f"Linha {i + 1} (separe os {n + 1} valores por espaço): ").split()))
        matriz.append(linha)

    try:
        solucao = gauss_com_pivotacao_parcial(matriz, n)
        print("\nSolução do sistema:")
        for i, valor in enumerate(solucao):
            print(f"x{i + 1} = {valor:.4f}")
    except ValueError as e:
        print(f"\nErro: {e}")


if __name__ == "__main__":
    main()
