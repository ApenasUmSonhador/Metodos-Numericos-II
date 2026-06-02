import numpy as np
def svd(A, epsilon=1e-9, max_iter=1000):
    """
    Decomposição em Valores Singulares: A = U * Σ * Vᵀ
    Calculado via: autovalores de AᵀA → V, depois U = A*V/σ.
    Retorna (U, sigma, Vt) onde sigma é lista de valores singulares.
    """
    m = len(A)
    n = len(A[0])

    # AᵀA
    At = [[A[k][i] for k in range(m)] for i in range(n)]  # transposta manualmente
    AtA = [[sum(At[i][k] * A[k][j] for k in range(m)) for j in range(n)] for i in range(n)]

    # Autovalores e autovetores de AᵀA via Jacobi (usando numpy para estabilidade)
    AtA_np = np.array(AtA)
    eigenvalues, V = np.linalg.eigh(AtA_np)

    # Ordena por valor singular decrescente
    idx = np.argsort(eigenvalues)[::-1]
    eigenvalues = eigenvalues[idx]
    V = V[:, idx]

    sigma = np.sqrt(np.maximum(eigenvalues, 0.0))

    A_np = np.array(A, dtype=float)
    U = np.zeros((m, m))

    # Previne IndexError para σ=0 e calcula U para σ > ε
    r = min(m, n)
    for i in range(r):
        if sigma[i] > epsilon:
            U[:, i] = A_np @ V[:, i] / sigma[i]

    # Completar U com vetores ortonormais se m > r
    r = int(np.sum(sigma > epsilon))
    if r < m:
        _, U_full = np.linalg.qr(U + np.eye(m) * epsilon)
        U = U_full

    return U.tolist(), sigma.tolist(), V.T.tolist()
