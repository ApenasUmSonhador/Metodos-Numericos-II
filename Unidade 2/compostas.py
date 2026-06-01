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

def _composta(formula_simples, a, b, n, f):
    """Aplica qualquer fórmula simples em n subintervalos."""
    h = (b - a) / n
    return sum(formula_simples(a + i*h, a + (i+1)*h, f) for i in range(n))

def nc_fechado_trapezio_comp(a, b, n, f):
    return _composta(nc_fechado_trapezio, a, b, n, f)

def nc_fechado_simpson_comp(a, b, n, f):
    if n % 2 != 0:
        raise ValueError("n deve ser par para Simpson composto.")
    return _composta(nc_fechado_simpson, a, b, n, f)

def nc_fechado_3_8_comp(a, b, n, f):
    if n % 3 != 0:
        raise ValueError("n deve ser múltiplo de 3 para 3/8 composto.")
    return _composta(nc_fechado_3_8, a, b, n, f)

def nc_aberto_meio_comp(a, b, n, f):
    return _composta(nc_aberto_meio, a, b, n, f)

def nc_aberto_2_comp(a, b, n, f):
    return _composta(nc_aberto_2, a, b, n, f)

def nc_aberto_3_comp(a, b, n, f):
    return _composta(nc_aberto_3, a, b, n, f)

def nc_aberto_4_comp(a, b, n, f):
    return _composta(nc_aberto_4, a, b, n, f)
