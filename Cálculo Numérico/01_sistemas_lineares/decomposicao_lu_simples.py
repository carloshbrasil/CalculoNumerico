def decomposicao_lu(A, n):
    L = [[0.0] * n for _ in range(n)]
    U = [[0.0] * n for _ in range(n)]

    for i in range(n):
        for k in range(i, n):
            soma = sum(L[i][j] * U[j][k] for j in range(i))
            U[i][k] = A[i][k] - soma

        if U[i][i] == 0:
            raise ValueError("Pivô nulo encontrado; a matriz requer pivotação (use PLU).")

        for k in range(i, n):
            if i == k:
                L[i][i] = 1.0
            else:
                soma = sum(L[k][j] * U[j][i] for j in range(i))
                L[k][i] = (A[k][i] - soma) / U[i][i]
    return L, U


def resolver_lu(L, U, b, n):
    y = [0.0 for _ in range(n)]
    for i in range(n):
        y[i] = b[i] - sum(L[i][j] * y[j] for j in range(i))

    x = [0.0 for _ in range(n)]
    for i in range(n - 1, -1, -1):
        x[i] = (y[i] - sum(U[i][j] * x[j] for j in range(i + 1, n))) / U[i][i]
    return x


def main():
    n = int(input("Digite a ordem da matriz quadrada (n): "))
    A = []
    print("Digite a matriz A (coeficientes):")
    for i in range(n):
        linha = list(map(float, input(f"Linha {i + 1}: ").split()))
        A.append(linha)

    b = list(map(float, input("Digite o vetor b (termos independentes): ").split()))

    try:
        L, U = decomposicao_lu(A, n)
        x = resolver_lu(L, U, b, n)
        print("\nSolução do sistema:")
        for i, valor in enumerate(x):
            print(f"x{i + 1} = {valor:.4f}")
    except ValueError as e:
        print(f"\nErro: {e}")


if __name__ == "__main__":
    main()
