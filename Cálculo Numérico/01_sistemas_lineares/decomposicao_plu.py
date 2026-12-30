def decomposicao_plu(A, n):
    L = [[0.0] * n for _ in range(n)]
    U = [linha[:] for linha in A]
    P = [[float(i == j) for j in range(n)] for i in range(n)]

    for i in range(n):
        max_linha = max(range(i, n), key=lambda k: abs(U[k][i]))
        if i != max_linha:
            U[i], U[max_linha] = U[max_linha], U[i]
            P[i], P[max_linha] = P[max_linha], P[i]
            for j in range(i):
                L[i][j], L[max_linha][j] = L[max_linha][j], L[i][j]

        if U[i][i] == 0:
            raise ValueError("Pivô nulo encontrado; matriz singular.")

        for j in range(i + 1, n):
            fator = U[j][i] / U[i][i]
            L[j][i] = fator
            for k in range(i, n):
                U[j][k] -= fator * U[i][k]

    for i in range(n):
        L[i][i] = 1.0

    return P, L, U


def resolver_plu(P, L, U, b, n):
    Pb = [sum(P[i][j] * b[j] for j in range(n)) for i in range(n)]

    y = [0.0 for _ in range(n)]
    for i in range(n):
        y[i] = Pb[i] - sum(L[i][j] * y[j] for j in range(i))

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
        P, L, U = decomposicao_plu(A, n)
        x = resolver_plu(P, L, U, b, n)
        print("\nSolução do sistema:")
        for i, valor in enumerate(x):
            print(f"x{i + 1} = {valor:.4f}")
    except ValueError as e:
        print(f"\nErro: {e}")


if __name__ == "__main__":
    main()
