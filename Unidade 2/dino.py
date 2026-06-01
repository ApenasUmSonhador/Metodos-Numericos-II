import math

def dino_exponencial_simples(a, b, n, f):
    """
    Quadratura Exponencial Simples ("Dino").
    Usa a transformação t = e^x para mapear o integrando para coordenadas
    exponencialmente espaçadas, concentrando pontos próximos a 'a'.
    Aplica a regra do trapézio no espaço transformado.

    Útil para funções com singularidades ou crescimento rápido próximo a 'a'.
    ∫_a^b f(x) dx  com mudança de variável x = a + (b-a)*(e^t - 1)/(e^T - 1)
    """
    T = math.log(n + 1)          # limite superior no espaço t
    dt = T / n
    resultado = 0.0
    fator_norm = (b - a) / (math.exp(T) - 1)

    def x_de_t(t):
        return a + fator_norm * (math.exp(t) - 1)

    def jacobiano(t):
        return fator_norm * math.exp(t)

    # Trapézio no espaço t ∈ [0, T]
    for i in range(n + 1):
        t = i * dt
        peso = dt * (0.5 if i == 0 or i == n else 1.0)
        resultado += peso * f(x_de_t(t)) * jacobiano(t)

    return resultado


def dino_exponencial_dupla(a, b, n, f):
    """
    Quadratura de Dupla Exponencial ("Tanh-Sinh" / "Dino Dupla").
    Transformação: x = (a+b)/2 + (b-a)/2 * tanh(π/2 * sinh(t))
    Concentra pontos nas duas extremidades do intervalo [a, b], sendo
    ideal para funções com singularidades integrais nos dois extremos.

    ∫_a^b f(x) dx  com t ∈ [-T, T], passo h = 2T/n
    """
    T = 3.5       # nível de truncamento (cobre ±3.5 sinh levels)
    h = 2 * T / n
    c = (a + b) / 2.0
    r = (b - a) / 2.0
    resultado = 0.0

    for i in range(n + 1):
        t = -T + i * h
        st = math.sinh(t)
        ct = math.cosh(t)
        phi  = math.tanh(math.pi / 2 * st)
        dphi = (math.pi / 2 * ct) / (math.cosh(math.pi / 2 * st) ** 2)
        x = c + r * phi
        peso = h * (0.5 if i == 0 or i == n else 1.0)
        resultado += peso * f(x) * r * dphi

    return resultado

