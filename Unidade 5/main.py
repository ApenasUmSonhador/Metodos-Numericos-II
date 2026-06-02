from metodos_PVC import (
    diferencas_finitas_1D, 
    diferencas_finitas_2D,
    elementos_finitos_1D
    )

if __name__ == "__main__":
    sep = "=" * 60
    print(sep)
    print("UNIDADE 5 - PVC")
    print(sep)
    x_df, u_df = diferencas_finitas_1D(N=20, dx=0.1, u_esq=10.0, u_dir=1.0)
    print("Diferenças Finitas 1D (primeiros 5 pontos):")
    for i in range(5):
        print(f"  x={x_df[i]:.2f}  u={u_df[i]:.6f}")
    print()
    u2d = diferencas_finitas_2D(nx=5, ny=5, Lx=1.0, Ly=1.0,
                                  f_fonte=lambda x, y: 1.0)
    print("Diferenças Finitas 2D 5×5 (nós interiores, Poisson ∇²u=-1):")
    for row in u2d[1:-1]:
        print("  " + "  ".join(f"{v:7.4f}" for v in row[1:-1]))
    print()
    x_ef, u_ef = elementos_finitos_1D(n_nos=21, L=2.0, u_esq=10.0, u_dir=1.0)
    print("Elementos Finitos 1D (primeiros 5 nós):")
    for i in range(5):
        print(f"  x={x_ef[i]:.2f}  u={u_ef[i]:.6f}")