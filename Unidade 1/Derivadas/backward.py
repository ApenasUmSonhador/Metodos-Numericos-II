from funcao import func_derivada

#  Derivada Primeira 
def derivada_primeira_backward(x, dx, ordem):
    """
    Filosofia Backward para a primeira derivada.
    ordens: 1, 2, 3 e 4.
    """
    f = func_derivada
    if ordem == 1:
        return (f(x) - f(x - dx)) / dx
    elif ordem == 2:
        return (3*f(x) - 4*f(x-dx) + f(x-2*dx)) / (2*dx)
    elif ordem == 3:
        return (11*f(x) - 18*f(x-dx) + 9*f(x-2*dx) - 2*f(x-3*dx)) / (6*dx)
    elif ordem == 4:
        return (25*f(x) - 48*f(x-dx) + 36*f(x-2*dx) - 16*f(x-3*dx) + 3*f(x-4*dx)) / (12*dx)

#  Derivada Segunda
def derivada_segunda_backward(x, dx, ordem):
    """
    Filosofia Backward para a segunda derivada.
    ordens: 1, 2 e 3
    """
    f = func_derivada
    if ordem == 1:
        return (f(x) - 2*f(x-dx) + f(x-2*dx)) / dx**2
    elif ordem == 2:
        return (2*f(x) - 5*f(x-dx) + 4*f(x-2*dx) - f(x-3*dx)) / dx**2
    elif ordem == 3:
        return (35*f(x) - 104*f(x-dx) + 114*f(x-2*dx) - 56*f(x-3*dx) + 11*f(x-4*dx)) / (12*dx**2)

#  Derivada Terceira
def derivada_terceira_backward(x, dx, ordem):
    """
    Filosofia Backward para a terceira derivada.
    ordens: 1, 2, 3 e 4.
    """
    f = func_derivada
    if ordem == 1:
        return (f(x) - 3*f(x-dx) + 3*f(x-2*dx) - f(x-3*dx)) / dx**3
    elif ordem == 2:
        return (5*f(x) - 18*f(x-dx) + 24*f(x-2*dx) - 14*f(x-3*dx) + 3*f(x-4*dx)) / (2*dx**3)
    elif ordem == 3:
        return (17*f(x) - 71*f(x-dx) + 118*f(x-2*dx) - 98*f(x-3*dx) + 41*f(x-4*dx) - 7*f(x-5*dx)) / (4*dx**3)
    elif ordem == 4:
        return (49*f(x) - 232*f(x-dx) + 461*f(x-2*dx) - 496*f(x-3*dx) + 307*f(x-4*dx) - 104*f(x-5*dx) + 15*f(x-6*dx)) / (8*dx**3)
