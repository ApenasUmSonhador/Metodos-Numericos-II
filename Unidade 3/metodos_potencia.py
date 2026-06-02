from metodos_aux import (
    _normaliza, 
    _mat_vec, 
    _dot,
    _inversa_gauss_jordan
)

def metodo_potencia_regular(A, v0, epsilon=1e-6, max_iter=10000):
    """Potência Regular: retorna (autovalor dominante, autovetor)."""
    v = _normaliza(v0[:])
    lam_novo, lam_velho = 0.0, 0.0
    for _ in range(max_iter):
        lam_velho = lam_novo
        v_old = _normaliza(v)
        v = _mat_vec(A, v_old)
        lam_novo = _dot(v_old, v)
        if abs(lam_novo - lam_velho) / (abs(lam_novo) + 1e-300) < epsilon:
            break
    return lam_novo, _normaliza(v)


def metodo_potencia_inversa(A, v0, epsilon=1e-6, max_iter=10000):
    """Potência Inversa: retorna (menor autovalor em módulo, autovetor)."""
    A_inv = _inversa_gauss_jordan(A)
    lam_inv, vetor = metodo_potencia_regular(A_inv, v0, epsilon, max_iter)
    return 1.0 / lam_inv, _normaliza(vetor)


def metodo_potencia_deslocamento(A, v0, u, epsilon=1e-6, max_iter=10000):
    """
    Potência com Deslocamento: retorna autovalor mais próximo de u.
    A_shift = A - u*I  →  potência inversa  →  λ = resultado + u
    """
    n = len(A)
    A_shift = [[A[i][j] - (u if i == j else 0.0) for j in range(n)] for i in range(n)]
    lam_shift, vetor = metodo_potencia_inversa(A_shift, v0, epsilon, max_iter)
    return lam_shift + u, vetor

