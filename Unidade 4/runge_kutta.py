def runge_kutta4(f, y0, t0, tf, dt):
    """
    Runge-Kutta de 4ª ordem para dy/dt = f(t, y).
    Retorna (t_vals, y_vals).
    """
    t, y = t0, y0
    t_vals, y_vals = [t], [y]
    while t < tf - 1e-12:
        k1 = f(t,          y)
        k2 = f(t + dt/2,   y + dt*k1/2)
        k3 = f(t + dt/2,   y + dt*k2/2)
        k4 = f(t + dt,     y + dt*k3)
        y  = y + (dt/6) * (k1 + 2*k2 + 2*k3 + k4)
        t += dt
        t_vals.append(t)
        y_vals.append(y)
    return t_vals, y_vals


def runge_kutta4_sistema(F, estado0, t0, tf, dt):
    """
    Runge-Kutta 4ª ordem para sistema dy/dt = F(t, y).
    F(t, y) retorna lista de derivadas.
    """
    t = t0
    y = list(estado0)
    t_vals, estados = [t], [y[:]]
    while t < tf - 1e-12:
        k1 = F(t,          y)
        k2 = F(t + dt/2,   [y[i] + dt*k1[i]/2 for i in range(len(y))])
        k3 = F(t + dt/2,   [y[i] + dt*k2[i]/2 for i in range(len(y))])
        k4 = F(t + dt,     [y[i] + dt*k3[i]   for i in range(len(y))])
        y  = [y[i] + dt*(k1[i] + 2*k2[i] + 2*k3[i] + k4[i])/6 for i in range(len(y))]
        t += dt
        t_vals.append(t)
        estados.append(y[:])
    return t_vals, estados
