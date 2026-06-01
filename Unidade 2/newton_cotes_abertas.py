def nc_aberto_meio(a, b, f):
    """Ponto médio (grau 0, 1 ponto interior)."""
    return (b - a) * f((a + b) / 2.0)


def nc_aberto_2(a, b, f):
    """Fórmula aberta de grau 1 (2 pontos interiores)."""
    h = (b - a) / 3.0
    return (3.0/2.0) * h * (f(a+h) + f(a+2*h))


def nc_aberto_3(a, b, f):
    """Fórmula aberta de grau 2 (3 pontos interiores)."""
    h = (b - a) / 4.0
    return (4.0/3.0) * h * (2*f(a+h) - f(a+2*h) + 2*f(a+3*h))


def nc_aberto_4(a, b, f):
    """Fórmula aberta de grau 3 (4 pontos interiores)."""
    h = (b - a) / 5.0
    return (5.0/24.0) * h * (11*f(a+h) + f(a+2*h) + f(a+3*h) + 11*f(a+4*h))
