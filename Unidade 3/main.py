from metodos_potencia import (
    metodo_potencia_regular,
    metodo_potencia_inversa,
    metodo_potencia_deslocamento
)
from householder import householder
from metodos_QR import metodo_QR, householder_QR
from jacobi import jacobi
from metodo_SVD import svd


if __name__ == "__main__":
    sep = "=" * 60
    print(sep)
    print("UNIDADE 3 — AUTOVALORES E AUTOVETORES")
    print(sep)
    A3 = [[2, -1, 0], [-1, 2, -1], [0, -1, 2]]
    v0 = [1.0, 1.0, 1.0]
    print("Matriz A = [[2,-1,0],[-1,2,-1],[0,-1,2]]")
    print("Autovalores exatos: 2-√2 ≈ 0.586, 2.0, 2+√2 ≈ 3.414")
    lam, vec = metodo_potencia_regular(A3, v0)
    print(f"  Potência Regular: λ = {lam:.6f}")
    lam, vec = metodo_potencia_inversa(A3, v0)
    print(f"  Potência Inversa: λ = {lam:.6f}")
    lam, vec = metodo_potencia_deslocamento(A3, v0, u=2.1)
    print(f"  Potência Deslocamento (u=2.1): λ = {lam:.6f}")

    print()
    
    A5 = [
        [10, 2, 3, 4, 5],
        [ 2, 9, 4, 1, 2],
        [ 3, 4, 8, 6, 3],
        [ 4, 1, 6, 7, 4],
        [ 5, 2, 3, 4, 6]
    ]
    A_tri, H = householder(A5)
    print("Householder (5×5) — matriz tridiagonal obtida:")
    for row in A_tri:
        print("  " + "  ".join(f"{v:8.4f}" for v in row))

    print()

    avals_qr, avecs_qr = metodo_QR(A3)
    print(f"  QR autovalores: {[round(v,6) for v in avals_qr]}")
    avals_hqr, _ = householder_QR(A3)
    print(f"  Householder→QR: {[round(v,6) for v in avals_hqr]}")
    avals_j, _ = jacobi(A3)
    print(f"  Jacobi:         {[round(v,6) for v in avals_j]}")
    
    print()

    A_svd = [[1, 2, 3], [4, 5, 6]]
    U, sigma, Vt = svd(A_svd)
    print(f"SVD de [[1,2,3],[4,5,6]]")
    print(f"  Valores singulares: {[round(s,6) for s in sigma[:3]]}")
