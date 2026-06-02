def euler_explicito_pvi1(f, y0, t0, tf, dt):
    """
    Euler Explícito para dy/dt = f(t, y).
    Retorna listas (t_vals, y_vals).
    """
    t, y = t0, y0
    t_vals, y_vals = [t], [y]
    while t < tf - 1e-12:
        y = y + dt * f(t, y)
        t = t + dt
        t_vals.append(t)
        y_vals.append(y)
    return t_vals, y_vals


def euler_explicito_pvi2(F, estado0, t0, tf, dt):
    """
    Euler Explícito para sistema de 1ª ordem dy/dt = F(t, y).
    estado0: lista/array de condições iniciais.
    F(t, y): retorna lista de derivadas.
    Retorna (t_vals, estados).
    """
    t = t0
    y = list(estado0)
    t_vals, estados = [t], [y[:]]
    while t < tf - 1e-12:
        dy = F(t, y)
        y = [y[i] + dt * dy[i] for i in range(len(y))]
        t += dt
        t_vals.append(t)
        estados.append(y[:])
    return t_vals, estados
