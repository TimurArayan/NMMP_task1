
import numpy as np

def explicit_transport(a, X, Nx, T, U0, mu, against_flow=True, C=1.0):

    h_x = X / Nx
    h_t = C * h_x / abs(a)
    _lambda = a * h_t / h_x

    X_grid = np.linspace(0, X, Nx + 1)
    U = np.array([U0(x) for x in X_grid], dtype=float)
    t = 0.0

    times = [t]
    solutions = [U.copy()]

    while t < T - 1e-12:
        t_new = t + h_t
        U_new = np.zeros_like(U)

        if against_flow:
            if a > 0:
                U_new[0] = mu(t_new)
                for i in range(1, Nx + 1):
                    U_new[i] = (1 - _lambda) * U[i] + _lambda * U[i - 1]
            else: 
                U_new[-1] = mu(t_new)
                for i in range(Nx - 1, -1, -1):
                    U_new[i] = (1 + _lambda) * U[i] - _lambda * U[i + 1]

        else:  
            if a > 0:
                U_new[-1] = mu(t_new)
                for i in range(0, Nx):
                    U_new[i] = (1 + _lambda) * U[i] - _lambda * U[i + 1]
            else:
                U_new[0] = mu(t_new)
                for i in range(1, Nx + 1):
                    U_new[i] = (1 - _lambda) * U[i] + _lambda * U[i - 1]

        U = U_new
        t = t_new

        times.append(t)
        solutions.append(U.copy())

    return np.array(times), np.array(solutions), X_grid, h_t, _lambda



def explicit_transport_variable_a(a, X, Nx, T, U0, mu, against_flow=True, C=1.0):

    X_grid = np.linspace(0, X, Nx + 1)
    h_x = X / Nx

    U = np.array([U0(x) for x in X_grid], dtype=float)
    t = 0.0

    times = [t]
    solutions = [U.copy()]

    while t < T - 1e-12:
        a_vals = np.array([a(x, t) for x in X_grid], dtype=float)
        a_plus = 0.5 * (a_vals + np.abs(a_vals))
        a_minus = 0.5 * (a_vals - np.abs(a_vals))

        a_max = np.max(np.abs(a_vals))
        h_t = C * h_x / a_max if a_max > 1e-12 else h_x  
        lam = a_vals * h_t / h_x

        U_new = np.zeros_like(U)

        if against_flow:
            for i in range(1, Nx):
                U_new[i] = U[i] - (h_t / h_x) * (
                    a_plus[i] * (U[i] - U[i - 1]) + a_minus[i] * (U[i + 1] - U[i])
                )
        else:
        
            for i in range(1, Nx):
                U_new[i] = U[i] + (h_t / h_x) * (
                    a_plus[i] * (U[i + 1] - U[i]) + a_minus[i] * (U[i] - U[i - 1])
                )

        
        if a_vals[0] > 0:    
            U_new[0] = mu(t + h_t)
        else:                   
            U_new[0] = U[1]

        if a_vals[-1] < 0:    
            U_new[-1] = mu(t + h_t)
        else:                  
            U_new[-1] = U[-2]

        U = U_new
        t += h_t

        times.append(t)
        solutions.append(U.copy())

    lambda_max = np.max(np.abs(lam))
    return np.array(times), np.array(solutions), X_grid, h_t, lambda_max
