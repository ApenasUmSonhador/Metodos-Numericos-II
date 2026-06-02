import math

def _norma_vetor(v):
    return math.sqrt(sum(x**2 for x in v))


def _normaliza(v):
    n = _norma_vetor(v)
    return [x / n for x in v]


def _mat_vec(A, v):
    n = len(A)
    return [sum(A[i][j] * v[j] for j in range(n)) for i in range(n)]


def _dot(u, v):
    return sum(a * b for a, b in zip(u, v))


def _mat_mat(A, B):
    n = len(A)
    return [[sum(A[i][k] * B[k][j] for k in range(n)) for j in range(n)] for i in range(n)]


def _identidade(n):
    return [[1.0 if i == j else 0.0 for j in range(n)] for i in range(n)]


def _transposta(A):
    n = len(A)
    return [[A[j][i] for j in range(n)] for i in range(n)]


def _copia(A):
    return [row[:] for row in A]


def _inversa_gauss_jordan(A):
    """Inversão de matriz n×n por eliminação de Gauss-Jordan."""
    n = len(A)
    temp = [row[:] for row in A]
    inv  = _identidade(n)
    for i in range(n):
        diag = temp[i][i]
        for j in range(n):
            temp[i][j] /= diag
            inv[i][j]  /= diag
        for k in range(n):
            if k != i:
                fator = temp[k][i]
                for j in range(n):
                    temp[k][j] -= fator * temp[i][j]
                    inv[k][j]  -= fator * inv[i][j]
    return inv
