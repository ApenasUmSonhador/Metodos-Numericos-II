def nc_fechado_trapezio(a, b, f):
    """Regra do Trapézio (grau 1, 2 pontos)."""
    return (b - a) * (f(a) + f(b)) / 2.0


def nc_fechado_simpson(a, b, f):
    """Regra de Simpson 1/3 (grau 2, 3 pontos)."""
    m = (a + b) / 2.0
    return (b - a) * (f(a) + 4*f(m) + f(b)) / 6.0


def nc_fechado_3_8(a, b, f):
    """Regra de Simpson 3/8 (grau 3, 4 pontos)."""
    h = (b - a) / 3.0
    return (3*h/8.0) * (f(a) + 3*f(a+h) + 3*f(a+2*h) + f(b))
