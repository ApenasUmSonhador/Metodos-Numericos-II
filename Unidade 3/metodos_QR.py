import math
from metodos_aux import (
    _mat_mat,
    _identidade,
    _transposta,
    _copia,
)
from householder import householder

def _rotacao_givens(A, i, j, n, eps=1e-6):
    """Constrói a matriz de rotação de Givens Jᵢⱼ para zerar A[i][j]."""
    J = _identidade(n)
    if abs(A[i][j]) <= eps:
        return J
    if abs(A[j][j]) <= eps:
        theta = math.pi / 2 if A[i][j] < 0 else -math.pi / 2
    else:
        theta = math.atan2(-A[i][j], A[j][j])
    c, s = math.cos(theta), math.sin(theta)
    J[i][i] =  c;  J[j][j] = c
    J[i][j] =  s;  J[j][i] = -s
    return J


def decomposicao_QR(A):
    """
    Decompõe A em Q * R via rotações de Givens.
    Retorna (Q, R).
    """
    n = len(A)
    QT = _identidade(n)
    R  = _copia(A)

    for j in range(n - 1):
        for i in range(j + 1, n):
            J = _rotacao_givens(R, i, j, n)
            R  = _mat_mat(J, R)
            QT = _mat_mat(J, QT)

    Q = _transposta(QT)
    return Q, R


def metodo_QR(A, epsilon=1e-6, max_iter=5000):
    """
    Método QR iterativo para autovalores e autovetores.
    Retorna (autovalores, matriz_de_autovetores).
    """
    n = len(A)
    P = _identidade(n)
    A_it = _copia(A)

    for _ in range(max_iter):
        Q, R = decomposicao_QR(A_it)
        A_it = _mat_mat(R, Q)
        P    = _mat_mat(P, Q)

        soma_off = sum(A_it[i][j]**2 for i in range(1, n) for j in range(i))
        if soma_off < epsilon:
            break

    autovalores = [A_it[i][i] for i in range(n)]
    return autovalores, P


def householder_QR(A, epsilon=1e-6):
    """
    Pipeline completo: Householder → QR.
    Retorna (autovalores, autovetores).
    """
    A_tri, H = householder(A)
    autovalores, P_tri = metodo_QR(A_tri, epsilon)
    # Autovetores no espaço original: H * P_tri
    autovetores = _mat_mat(H, P_tri)
    return autovalores, autovetores
