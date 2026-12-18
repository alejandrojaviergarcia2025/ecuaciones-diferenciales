"""Campo de direcciones y curvas solución de y' = f(x, y)."""

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

X0, Y0 = 0.0, 2.0  # punto inicial
X_MAX = 4.0
PASO = 0.1


def f(x, y):
    """Lado derecho de la ecuación: y' = -x*y."""
    return -x * y


def exacta(x, x0, y0):
    """Solución exacta de y' = -x*y que pasa por (x0, y0)."""
    return y0 * np.exp((x0**2 - x**2) / 2)


def rk4(f, x0, y0, x_fin, paso):
    """Resuelve y' = f(x, y) con Runge-Kutta de orden 4."""
    n = max(1, int(np.ceil(abs(x_fin - x0) / paso)))
    xs = np.linspace(x0, x_fin, n + 1)
    h = (x_fin - x0) / n  # negativo si vamos hacia la izquierda
    ys = np.empty(n + 1)
    ys[0] = y0
    for i in range(n):
        x, y = xs[i], ys[i]
        k1 = f(x, y)
        k2 = f(x + h / 2, y + h * k1 / 2)
        k3 = f(x + h / 2, y + h * k2 / 2)
        k4 = f(x + h, y + h * k3)
        ys[i + 1] = y + h * (k1 + 2 * k2 + 2 * k3 + k4) / 6
    return xs, ys


def curva(x0, y0):
    """Une la parte izquierda y la derecha de la solución."""
    xi, yi = rk4(f, x0, y0, -X_MAX, PASO)
    xd, yd = rk4(f, x0, y0, X_MAX, PASO)
    return np.concatenate([xi[::-1], xd[1:]]), np.concatenate([yi[::-1], yd[1:]])


def main():
    fig, ax = plt.subplots(figsize=(9, 5.5))

    # Rayitas de pendiente, todas con la misma longitud
    gx, gy = np.meshgrid(np.linspace(-4, 4, 25), np.linspace(-2.5, 2.5, 17))
    m = f(gx, gy)
    largo = np.hypot(1, m)
    ax.quiver(gx, gy, 1 / largo, m / largo, angles="xy", pivot="mid",
              headwidth=0, headlength=0, headaxislength=0,
              color="#1D9E75", width=0.002, scale=38)

    # Otras soluciones de la misma familia
    for y0 in (-2, -1, 0, 1):
        ax.plot(*curva(0, y0), color="#878787", lw=1.2)

    # Solución que pasa por el punto inicial
    x, y = curva(X0, Y0)
    ax.plot(x, y, color="#534AB7", lw=3, label="Solución")
    ax.plot(X0, Y0, "o", color="#D85A30", ms=9, label="Punto inicial")

    ax.set(xlim=(-4.2, 4.2), ylim=(-2.7, 2.7), xlabel="x", ylabel="y",
           title="y' = -xy")
    ax.axhline(0, color="black", lw=0.6)
    ax.axvline(0, color="black", lw=0.6)
    ax.legend(loc="lower right")
    fig.tight_layout()
    fig.savefig("campo.png", dpi=150)

    error = np.max(np.abs(y - exacta(x, X0, Y0)))
    print("Gráfico guardado en campo.png")
    print(f"Error máximo de RK4 contra la exacta: {error:.2e}")


if __name__ == "__main__":
    main()
