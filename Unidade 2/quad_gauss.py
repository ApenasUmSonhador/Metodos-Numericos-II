import math

def gauss_legendre(a, b, n, f):
    """
    Gauss-Legendre em [a, b] com n = 2, 3 ou 4 pontos.
    Intervalo transformado de [-1,1] para [a,b].
    """
    tabela = {
        2: ([-0.5773502692,  0.5773502692],
            [ 1.0,           1.0]),
        3: ([-0.7745966692,  0.0,          0.7745966692],
            [ 0.5555555556,  0.8888888889, 0.5555555556]),
        4: ([-0.8611363116, -0.3399810436, 0.3399810436, 0.8611363116],
            [ 0.3478548451,  0.6521451549, 0.6521451549, 0.3478548451]),
    }
    pontos, pesos = tabela[n]
    resultado = sum(
        w * f(((b + a) + (b - a)*xi) / 2)
        for xi, w in zip(pontos, pesos)
    )
    return resultado * (b - a) / 2


def gauss_hermite(n, f):
    """
    Gauss-Hermite com n = 2, 3 ou 4 pontos.
    Quadratura para integrais do tipo ∫ e^(-x²) g(x) dx em (-∞, +∞).
    f deve ser a função g(x) (sem o peso e^(-x²)).
    """
    tabela = {
        2: ([-0.7071067812, 0.7071067812],
            [ 0.8862269255, 0.8862269255]),
        3: ([-1.2247448714, 0.0,          1.2247448714],
            [ 0.2954089756, 1.1816359006, 0.2954089752]),
        4: ([-1.6506801239, -0.5246476233, 0.5246476233, 1.6506801239],
            [ 0.0813128354,  0.8049140900, 0.8049140900, 0.0813128354]),
    }
    pontos, pesos = tabela[n]
    return sum(w * f(xi) for xi, w in zip(pontos, pesos))


def gauss_laguerre(n, f):
    """
    Gauss-Laguerre com n = 2, 3 ou 4 pontos.
    Quadratura para integrais do tipo ∫₀^∞ e^(-x) g(x) dx.
    f deve ser a função g(x) (sem o peso e^(-x)).
    """
    tabela = {
        2: ([0.5857864376, 3.4142135624],
            [0.8535533906, 0.1464466094]),
        3: ([0.4157745568, 2.2942803603, 6.2899450829],
            [0.7110930099, 0.2785177336, 0.0103892565]),
        4: ([0.3225476896, 1.7457611012, 4.5366202969, 9.3950709123],
            [0.6031541043, 0.3574186924, 0.0388879085, 0.0005392947]),
    }
    pontos, pesos = tabela[n]
    return sum(w * f(xi) for xi, w in zip(pontos, pesos))


def gauss_chebyshev(n, f):
    """
    Gauss-Chebyshev de 1ª espécie com n = 2, 3 ou 4 pontos.
    Quadratura para ∫₋₁¹ f(x)/√(1-x²) dx.
    Os nós são calculados analiticamente: xᵢ = cos((2i-1)π / 2n).
    """
    peso = math.pi / n
    return sum(
        peso * f(math.cos((2*i - 1) * math.pi / (2*n)))
        for i in range(1, n + 1)
    )

