import math
from metodos_aux import (
    _identidade,
    _copia,
    _transposta,
    _mat_mat
)

def _jacobi_matriz(A, i, j, n, eps=1e-6):
    """Constrói a matriz de rotação de Jacobi para zerar A[i][j]."""
    J = _identidade(n)
    if abs(A[i][j]) <= eps:
        return J
    if abs(A[i][i] - A[j][j]) <= eps:
        theta = math.pi / 4.0
    else:
        theta = 0.5 * math.atan2(-2 * A[i][j], A[i][i] - A[j][j])
    c, s = math.cos(theta), math.sin(theta)
    J[i][i] =  c;  J[j][j] = c
    J[i][j] =  s;  J[j][i] = -s
    return J


def jacobi(A, epsilon=1e-6, max_iter=10000):
    """
    Método de Jacobi para autovalores e autovetores de matriz simétrica.
    Retorna (autovalores, autovetores).
    """
    n = len(A)
    A_it = _copia(A)
    J_acc = _identidade(n)

    for _ in range(max_iter):
        erro = 0.0
        for j in range(n - 1):
            for i in range(j + 1, n):
                if abs(A_it[i][j]) > epsilon:
                    erro += abs(A_it[i][j])
                    J_ij = _jacobi_matriz(A_it, i, j, n)
                    J_T  = _transposta(J_ij)
                    temp = _mat_mat(J_T, A_it)
                    A_it = _mat_mat(temp, J_ij)
                    J_acc = _mat_mat(J_acc, J_ij)
        if erro <= epsilon:
            break

    autovalores = [A_it[i][i] for i in range(n)]
    return autovalores, J_acc
