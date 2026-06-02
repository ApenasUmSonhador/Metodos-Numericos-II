from metodos_aux import (
    _copia,
    _identidade,
    _mat_mat,
    _norma_vetor
)
def householder(A):
    """
    Reduz A (simétrica) à forma tridiagonal via reflexões de Householder.
    Retorna (A_tridiag, H) onde H é a matriz acumulada de reflexões.
    """
    n = len(A)
    A_prev = _copia(A)
    H_acc  = _identidade(n)

    for i in range(n - 2):
        w = [0.0] * n
        for k in range(i + 1, n):
            w[k] = A_prev[k][i]

        norm_w = _norma_vetor(w)
        w_ref  = [0.0] * n
        w_ref[i + 1] = norm_w

        N = [w[k] - w_ref[k] for k in range(n)]
        norm_N = _norma_vetor(N)

        if norm_N < 1e-12:
            continue

        nvec = [x / norm_N for x in N]

        # H_i = I - 2 * nvec * nvec^T
        H_i = [[( -2.0 * nvec[r] * nvec[c]) + (1.0 if r == c else 0.0)
                for c in range(n)]
               for r in range(n)]

        # A_nova = H_i * A_prev * H_i  (H_i é simétrica: H_i^T = H_i)
        temp = _mat_mat(H_i, A_prev)
        A_prev = _mat_mat(temp, H_i)

        # Acumula H = H * H_i
        H_acc = _mat_mat(H_acc, H_i)

    return A_prev, H_acc
