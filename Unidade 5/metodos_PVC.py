import numpy as np
def diferencas_finitas_1D(N=20, dx=0.1, u_esq=10.0, u_dir=1.0, f_val=2.0):
    """
    Diferenças Finitas 1D para:
        u'' + 7*(2*dx)^{-1}*(u_{i+1} - u_{i-1}) - u = -f
    Exemplo padrão do projeto C: N=20, dx=0.1, u(0)=10, u(2)=1.
    Retorna (x_vals, u_vals) incluindo as condições de contorno.
    """
    dx2 = dx * dx
    central  = -2.0 / dx2 - 1.0
    esquerda =  1.0 / dx2 - 7.0 / (2.0 * dx)
    direita  =  1.0 / dx2 + 7.0 / (2.0 * dx)

    # Monta sistema tri-diagonal
    a = [[0.0] * N for _ in range(N)]
    b = [-f_val] * N

    for i in range(N):
        if i > 0:
            a[i][i-1] = esquerda
        a[i][i] = central
        if i < N - 1:
            a[i][i+1] = direita
        if i == 0:
            b[i] -= esquerda * u_esq
        if i == N - 1:
            b[i] -= direita  * u_dir

    # Eliminação de Gauss
    for i in range(N):
        for j in range(i + 1, N):
            if abs(a[i][i]) < 1e-300:
                continue
            fator = a[j][i] / a[i][i]
            for k in range(N):
                a[j][k] -= fator * a[i][k]
            b[j] -= fator * b[i]

    u = [0.0] * N
    for i in range(N - 1, -1, -1):
        u[i] = b[i]
        for j in range(i + 1, N):
            u[i] -= a[i][j] * u[j]
        u[i] /= a[i][i]

    x_vals = [0.0] + [dx * (i + 1) for i in range(N - 1)] + [dx * N]
    u_vals = [u_esq] + u[:-1] + [u_dir]
    return x_vals, u_vals


def diferencas_finitas_2D(nx=10, ny=10, Lx=1.0, Ly=1.0,
                           u_norte=0.0, u_sul=0.0,
                           u_leste=0.0, u_oeste=0.0,
                           f_fonte=lambda x, y: 0.0):
    """
    Diferenças Finitas 2D para equação de Poisson:
        ∂²u/∂x² + ∂²u/∂y² = -f(x, y)

    Condições de Dirichlet nas 4 bordas.
    Resolve o sistema linear pelo método de Gauss-Seidel.

    Retorna matriz u[i][j] com i=linha(y), j=coluna(x).
    """
    dx = Lx / (nx + 1)
    dy = Ly / (ny + 1)
    dx2 = dx * dx
    dy2 = dy * dy

    # u[i][j]: i=0..ny+1, j=0..nx+1 (inclui bordas)
    u = [[0.0] * (nx + 2) for _ in range(ny + 2)]

    # Condições de contorno
    for j in range(nx + 2):
        u[0][j]       = u_sul
        u[ny + 1][j]  = u_norte
    for i in range(ny + 2):
        u[i][0]       = u_oeste
        u[i][nx + 1]  = u_leste

    tol = 1e-6
    max_iter = 10000
    for _ in range(max_iter):
        max_diff = 0.0
        for i in range(1, ny + 1):
            y = i * dy
            for j in range(1, nx + 1):
                x = j * dx
                u_old = u[i][j]
                u[i][j] = (
                    (u[i][j+1] + u[i][j-1]) / dx2 +
                    (u[i+1][j] + u[i-1][j]) / dy2 +
                    f_fonte(x, y)
                ) / (2/dx2 + 2/dy2)
                max_diff = max(max_diff, abs(u[i][j] - u_old))
        if max_diff < tol:
            break

    return u


def elementos_finitos_1D(n_nos=201, L=2.0,
                          u_esq=10.0, u_dir=1.0,
                          f_val=2.0):
    """
    Elementos Finitos 1D para a equação:
        -u'' + 7*u' - u = f   em [0, L]
    com condições de Dirichlet em ambas as extremidades.

    Montagem da matriz de rigidez global (K) e vetor de forças (F)
    a partir de elementos lineares de 2 nós, seguida de Gauss-Seidel.
    Retorna (x_vals, u_vals).
    """
    n_elem = n_nos - 1
    dx = L / n_elem

    K = [[0.0] * n_nos for _ in range(n_nos)]
    F = [0.0] * n_nos

    for e in range(n_elem):
        # Matrizes locais (2×2)
        k_local = [[ 1/dx, -1/dx],
                   [-1/dx,  1/dx]]
        c_local = [[-7/2,   7/2],
                   [-7/2,   7/2]]
        m_local = [[dx/3,  dx/6],
                   [dx/6,  dx/3]]
        f_local = [f_val * dx / 2,
                   f_val * dx / 2]

        for a in range(2):
            for b_idx in range(2):
                K[e+a][e+b_idx] += k_local[a][b_idx] + c_local[a][b_idx] - m_local[a][b_idx]
            F[e+a] += f_local[a]

    # Condições de Dirichlet
    for j in range(n_nos):
        if j != 0:
            F[j] -= K[j][0] * u_esq
            K[0][j] = 0.0
            K[j][0] = 0.0
    K[0][0] = 1.0
    F[0] = u_esq

    for j in range(n_nos):
        if j != n_nos - 1:
            F[j] -= K[j][n_nos-1] * u_dir
            K[n_nos-1][j] = 0.0
            K[j][n_nos-1] = 0.0
    K[n_nos-1][n_nos-1] = 1.0
    F[n_nos-1] = u_dir

    # Resolve via numpy (sistema denso pequeno a moderado)
    K_np = np.array(K)
    F_np = np.array(F)
    U = np.linalg.solve(K_np, F_np)

    x_vals = [i * dx for i in range(n_nos)]
    return x_vals, U.tolist()
