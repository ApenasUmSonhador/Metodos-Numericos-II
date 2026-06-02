def preditor_corretor4(f, y0, t0, tf, dt):
    """
    Preditor-Corretor de 4ª ordem.
    Preditor: Adams-Bashforth 4 passos.
    Corretor: Adams-Moulton  4 passos.
    Os 3 primeiros passos são gerados por RK4.
    Retorna (t_vals, y_vals).
    """
    # Arranque com RK4
    t_vals, y_vals = [t0], [y0]
    t, y = t0, y0
    for _ in range(3):
        if t >= tf - 1e-12:
            break
        k1 = f(t,        y)
        k2 = f(t+dt/2,   y + dt*k1/2)
        k3 = f(t+dt/2,   y + dt*k2/2)
        k4 = f(t+dt,     y + dt*k3)
        y  = y + dt*(k1 + 2*k2 + 2*k3 + k4)/6
        t += dt
        t_vals.append(t)
        y_vals.append(y)

    # Passos Adams-Bashforth/Moulton
    while t < tf - 1e-12:
        i = len(y_vals) - 1
        f0 = f(t_vals[i],   y_vals[i])
        f1 = f(t_vals[i-1], y_vals[i-1])
        f2 = f(t_vals[i-2], y_vals[i-2])
        f3 = f(t_vals[i-3], y_vals[i-3])

        # Predição (Adams-Bashforth 4 passos)
        y_pred = y_vals[i] + dt/24 * (55*f0 - 59*f1 + 37*f2 - 9*f3)
        t_next = t + dt

        # Correção (Adams-Moulton 4 passos)
        fp = f(t_next, y_pred)
        y_corr = y_vals[i] + dt/24 * (9*fp + 19*f0 - 5*f1 + f2)

        t = t_next
        t_vals.append(t)
        y_vals.append(y_corr)

    return t_vals, y_vals
