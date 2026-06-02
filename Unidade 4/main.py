import math
from euler_explicito import euler_explicito_pvi1
from euler_implicito import euler_implicito_pvi1
from runge_kutta import runge_kutta4
from preditor_corretor import preditor_corretor4

if __name__ == "__main__":
    sep = "=" * 60
    print(sep)
    print("UNIDADE 4 — EDOs (PVI)")
    print(sep)
    f_pvi1 = lambda t, y: (2.0/3.0) * y
    sol_exata = lambda t: math.exp((2.0/3.0) * t)
    print("PVI-1: dy/dt = (2/3)*y,  y(0)=1")
    t_ex, y_ex = euler_explicito_pvi1(f_pvi1, 1.0, 0.0, 1.0, 0.1)
    print(f"  Euler Explícito  t=1: y={y_ex[-1]:.8f}  (exato={sol_exata(1.0):.8f})")
    t_im, y_im = [i*0.1 for i in range(11)], [1.0]
    y_n = 1.0
    for i in range(10):
        y_n = euler_implicito_pvi1(y_n, 0.1)
        y_im.append(y_n)
    print(f"  Euler Implícito  t=1: y={y_im[-1]:.8f}  (exato={sol_exata(1.0):.8f})")
    t_rk, y_rk = runge_kutta4(f_pvi1, 1.0, 0.0, 1.0, 0.1)
    print(f"  Runge-Kutta 4    t=1: y={y_rk[-1]:.8f}  (exato={sol_exata(1.0):.8f})")
    t_pc, y_pc = preditor_corretor4(f_pvi1, 1.0, 0.0, 1.0, 0.1)
    print(f"  Preditor-Corretor t=1: y={y_pc[-1]:.8f}  (exato={sol_exata(1.0):.8f})")
