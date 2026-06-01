from forward import (
    derivada_primeira_forward,
    derivada_segunda_forward,
    derivada_terceira_forward,
)
from backward import (
    derivada_primeira_backward,
    derivada_segunda_backward,
    derivada_terceira_backward,
)
from central import (
    derivada_primeira_central,
    derivada_segunda_central,
    derivada_terceira_central,
)

if __name__ == "__main__":
    sep = "=" * 60

    # ---- UNIDADE 1 ----
    print(sep)
    print("UNIDADE 1 — DERIVADAS")
    print(sep)
    x, dx = 8.0, 0.5
    print(f"Função: f(x) = x²  |  x = {x},  Δx = {dx}")
    print(f"Valor exato f'(x) = 2x = {2*x}")
    print(f"  1ª FW  Δ¹: {derivada_primeira_forward(x, dx, 1):.6f}")
    print(f"  1ª FW  Δ⁴: {derivada_primeira_forward(x, dx, 4):.6f}")
    print(f"  1ª BW  Δ¹: {derivada_primeira_backward(x, dx, 1):.6f}")
    print(f"  1ª BW  Δ⁴: {derivada_primeira_backward(x, dx, 4):.6f}")
    print(f"  1ª Cen Δ²: {derivada_primeira_central(x, dx, 2):.6f}")
    print(f"  1ª Cen Δ⁴: {derivada_primeira_central(x, dx, 4):.6f}")
    print()
    print(f"Valor exato f''(x) = 2")
    print(f"  2ª FW  Δ¹: {derivada_segunda_forward(x, dx, 1):.6f}")
    print(f"  2ª BW  Δ¹: {derivada_segunda_backward(x, dx, 1):.6f}")
    print(f"  2ª Cen Δ⁴: {derivada_segunda_central(x, dx, 4):.6f}")
    print()
    print(f"Valor exato f'''(x) = 0 (f(x)=x² → derivada 3ª = 0)")
    print(f"  3ª FW  Δ¹: {derivada_terceira_forward(x, dx, 1):.6f}")
    print(f"  3ª FW  Δ⁴: {derivada_terceira_forward(x, dx, 4):.6f}")
    print(f"  3ª BW  Δ¹: {derivada_terceira_backward(x, dx, 1):.6f}")
    print(f"  3ª BW  Δ⁴: {derivada_terceira_backward(x, dx, 4):.6f}")
    print(f"  3ª Cen Δ²: {derivada_terceira_central(x, dx, 2):.6f}")
    print(f"  3ª Cen Δ⁴: {derivada_terceira_central(x, dx, 4):.6f}")
