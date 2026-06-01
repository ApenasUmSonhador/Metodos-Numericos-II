
def integral_dupla_nc(ax, bx, ay, by, nx, ny, f):
    """
    Integral dupla ∫∫ f(x, y) dx dy em [ax, bx] × [ay, by]
    usando regra do Trapézio composta em ambas as direções.
    nx, ny: número de subintervalos em x e y.
    """
    hx = (bx - ax) / nx
    hy = (by - ay) / ny

    resultado = 0.0
    for i in range(nx + 1):
        x = ax + i * hx
        wx = hx * (0.5 if i == 0 or i == nx else 1.0)
        for j in range(ny + 1):
            y = ay + j * hy
            wy = hy * (0.5 if j == 0 or j == ny else 1.0)
            resultado += wx * wy * f(x, y)

    return resultado


def integral_dupla_simpson(ax, bx, ay, by, nx, ny, f):
    """
    Integral dupla via regra de Simpson composta (nx e ny devem ser pares).
    """
    if nx % 2 != 0 or ny % 2 != 0:
        raise ValueError("nx e ny devem ser pares para Simpson.")
    hx = (bx - ax) / nx
    hy = (by - ay) / ny

    def peso_simpson(i, n):
        if i == 0 or i == n:
            return 1
        return 4 if i % 2 != 0 else 2

    resultado = 0.0
    for i in range(nx + 1):
        x = ax + i * hx
        wx = peso_simpson(i, nx) * hx / 3
        for j in range(ny + 1):
            y = ay + j * hy
            wy = peso_simpson(j, ny) * hy / 3
            resultado += wx * wy * f(x, y)

    return resultado

