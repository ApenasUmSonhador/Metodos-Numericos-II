import math
from compostas import (
    nc_fechado_trapezio_comp,
    nc_fechado_simpson_comp,
    nc_fechado_3_8_comp,
    nc_aberto_meio_comp,
    nc_aberto_2_comp,
    nc_aberto_3_comp,
    nc_aberto_4_comp
)

from newton_cotes_fechadas import (
    nc_fechado_trapezio,
    nc_fechado_simpson,
    nc_fechado_3_8
)
from newton_cotes_abertas import (
    nc_aberto_meio,
    nc_aberto_2,   
    nc_aberto_3,
    nc_aberto_4
)

from quad_gauss import (
    gauss_legendre,
    gauss_hermite,
    gauss_laguerre,
    gauss_chebyshev
)

from dino import (
    dino_exponencial_simples,
    dino_exponencial_dupla
)

from integral_dupla import (
    integral_dupla_nc,
    integral_dupla_simpson
)

if __name__ == "__main__":
    sep = "=" * 60
    print(sep)
    print("UNIDADE 2 — INTEGRAÇÃO")
    print(sep)
    f1 = lambda x: x**3

    print()
    
    print("Newton-Cotes simples (fechadas e abertas) para ∫₀¹ x³ dx = 0.25")
    try:
        print(f"  Fechado Trapézio: {nc_fechado_trapezio(0,1,f1):.8f}")
    except Exception as e:
        print(f"  Fechado Trapézio: erro -> {e}")
    try:
        print(f"  Fechado Simpson:  {nc_fechado_simpson(0,1,f1):.8f}")
    except Exception as e:
        print(f"  Fechado Simpson: erro -> {e}")
    try:
        print(f"  Fechado 3/8:      {nc_fechado_3_8(0,1,f1):.8f}")
    except Exception as e:
        print(f"  Fechado 3/8: erro -> {e}")
    try:
        print(f"  Aberto Meio:      {nc_aberto_meio(0,1,f1):.8f}")
    except Exception as e:
        print(f"  Aberto Meio: erro -> {e}")
    try:
        print(f"  Aberto grau-1:    {nc_aberto_2(0,1,f1):.8f}")
    except Exception as e:
        print(f"  Aberto grau-1: erro -> {e}")
    try:
        print(f"  Aberto grau-2:    {nc_aberto_3(0,1,f1):.8f}")
    except Exception as e:
        print(f"  Aberto grau-2: erro -> {e}")
    try:
        print(f"  Aberto grau-3:    {nc_aberto_4(0,1,f1):.8f}")
    except Exception as e:
        print(f"  Aberto grau-3: erro -> {e}")

    print()

    print("Newton-Cotes compostas para ∫₀¹ x³ dx = 0.25")
    print(f"  NC Fechado Trapézio comp. n=12: {nc_fechado_trapezio_comp(0,1,12,f1):.8f}")
    print(f"  NC Fechado Simpson comp.  n=12: {nc_fechado_simpson_comp(0,1,12,f1):.8f}")
    print(f"  NC Fechado 3/8 comp.      n=12: {nc_fechado_3_8_comp(0,1,12,f1):.8f}")
    print(f"  NC Aberto Meio comp.      n=12: {nc_aberto_meio_comp(0,1,12,f1):.8f}")
    print(f"  NC Aberto grau-1 comp.    n=12: {nc_aberto_2_comp(0,1,12,f1):.8f}")
    print(f"  NC Aberto grau-2 comp.    n=12: {nc_aberto_3_comp(0,1,12,f1):.8f}")
    print(f"  NC Aberto grau-3 comp.    n=12: {nc_aberto_4_comp(0,1,12,f1):.8f}")
    
    print()
    
    print("Gauss-Legendre  ∫₁³ sin(x) dx ≈ 1.5299... (exato)")
    for n in (2, 3, 4):
        print(f"  Legendre n={n}: {gauss_legendre(1, 3, n, math.sin):.8f}")

    print()

    print("Gauss-Hermite  f(x)=x² → ∫ x² e^(-x²) dx = √π/2 ≈ 0.8862")
    for n in (2, 3, 4):
        print(f"  Hermite n={n}: {gauss_hermite(n, lambda x: x*x):.8f}")

    print()

    print("Gauss-Laguerre f(x)=x² → ∫₀∞ x² e^(-x) dx = 2.0")
    for n in (2, 3, 4):
        print(f"  Laguerre n={n}: {gauss_laguerre(n, lambda x: x*x):.8f}")

    print()

    print("Gauss-Chebyshev f(x)=x² → ∫₋₁¹ x²/√(1-x²) dx = π/2 ≈ 1.5708")
    for n in (2, 3, 4):
        print(f"  Chebyshev n={n}: {gauss_chebyshev(n, lambda x: x*x):.8f}")
    
    print()

    print("Dino Exponencial Simples  ∫₀¹ x³ dx ≈ 0.25")
    print(f"  Simples  n=50: {dino_exponencial_simples(0, 1, 50, f1):.8f}")
    print("Dino Exponencial Dupla    ∫₀¹ x³ dx ≈ 0.25")
    print(f"  Dupla    n=50: {dino_exponencial_dupla(0, 1, 50, f1):.8f}")
    
    print()

    f2d = lambda x, y: x * y
    print("Integral Dupla ∫₀¹∫₀¹ x*y dx dy = 0.25 (exato)")
    print(f"  Trapézio 2D nx=ny=20: {integral_dupla_nc(0,1,0,1,20,20,f2d):.8f}")
    print(f"  Simpson  2D nx=ny=20: {integral_dupla_simpson(0,1,0,1,20,20,f2d):.8f}")