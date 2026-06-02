
def euler_implicito_pvi1(y_n, dt, lamb=2.0/3.0):
    """
    Euler Implícito para dy/dt = λy.
    Fórmula fechada: y_{n+1} = y_n / (1 - λ*dt)
    """
    return y_n / (1.0 - lamb * dt)


def euler_implicito_pvi2_sistema(v_n, y_n, dt, k, m, g):
    """
    Euler Implícito para sistema de 2ª ordem:
      dv/dt = -g - (k/m)*v
      dy/dt = v
    Resolvido analiticamente (sistema linear 2x2).
    """
    coef = 1.0 + (k / m) * dt
    v_next = (v_n - g * dt) / coef
    y_next = y_n + dt * v_next
    return v_next, y_next


def euler_implicito_generico(f, y0, t0, tf, dt, tol=1e-8):
    """
    Euler Implícito genérico para dy/dt = f(t, y).
    Resolve y_{n+1} = y_n + dt*f(t_{n+1}, y_{n+1}) por iteração de ponto fixo.
    """
    t, y = t0, y0
    t_vals, y_vals = [t], [y]
    while t < tf - 1e-12:
        t_next = t + dt
        # Ponto fixo: y* = y_n + dt * f(t_{n+1}, y*)
        y_star = y  # estimativa inicial
        for _ in range(50):
            y_new = y + dt * f(t_next, y_star)
            if abs(y_new - y_star) < tol:
                break
            y_star = y_new
        y = y_new
        t = t_next
        t_vals.append(t)
        y_vals.append(y)
    return t_vals, y_vals

