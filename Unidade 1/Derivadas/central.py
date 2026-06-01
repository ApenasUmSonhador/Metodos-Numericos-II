from funcao import func_derivada

#  Derivada Primeira 
def derivada_primeira_central(x, dx, ordem):
    """
    Filosofia Central para a primeira derivada.
    ordens: 2 e 4, central não tem ordem 1 nem 3
    """
    f = func_derivada
    if ordem == 2:
        return (f(x + dx) - f(x - dx)) / (2*dx)
    elif ordem == 4:
        return (-f(x+2*dx) + 8*f(x+dx) - 8*f(x-dx) + f(x-2*dx)) / (12*dx)


#  Derivada Segunda 
def derivada_segunda_central(x, dx, ordem):
    """
    Central difference para a segunda derivada. 
    ordem: 2 e 4
    """
    f = func_derivada
    if ordem == 2:
        return (f(x+dx) - 2*f(x) + f(x-dx)) / dx**2
    elif ordem == 4:
        return (-f(x+2*dx) + 16*f(x+dx) - 30*f(x) + 16*f(x-dx) - f(x-2*dx)) / (12*dx**2)

#  Derivada Terceira 
def derivada_terceira_central(x, dx, ordem):
    """
    Filosofia Central para a terceira derivada.
    ordens: 2 e 4.
    """
    f = func_derivada
    if ordem == 2:
        return (f(x+2*dx) - 2*f(x+dx) + 2*f(x-dx) - f(x-2*dx)) / (2*dx**3)
    elif ordem == 4:
        return (-f(x+3*dx) + 8*f(x+2*dx) - 13*f(x+dx) + 13*f(x-dx) - 8*f(x-2*dx) + f(x-3*dx)) / (8*dx**3)
