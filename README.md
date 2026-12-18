# Ecuaciones diferenciales desde cero

Guía visual de ecuaciones diferenciales ordinarias: cómo resolverlas, cómo leer la curva solución y sus puntos, y cómo graficarlas en GeoGebra y Python.

**[Abrir la guía completa](https://alejandrojaviergarcia2025.github.io/ecuaciones-diferenciales/)**: todos los métodos con ejemplos, gráfico interactivo, circuitos RC y RLC, y 12 ejercicios con solución. Este README es el resumen.

![Campo de direcciones y curvas solución](campo.png)

## Contenido

| Archivo | Qué es |
|---|---|
| `README.md` | Este resumen |
| `index.html` | Guía completa con gráfico interactivo |
| `campo.py` | Dibuja el campo y compara la solución numérica con la exacta |
| `geogebra.txt` | Comandos para pegar en GeoGebra |
| `requirements.txt` | Librerías de Python |

## 1. La idea

Imagina un río: en cada lugar, una flecha te dice hacia dónde va la corriente. Si sueltas un barquito, su camino queda decidido.

| Río | Ecuación diferencial |
|---|---|
| Flechas | Pendientes $y' = f(x,y)$ |
| Dónde sueltas el barquito | Punto inicial $(x_0, y_0)$ |
| Su camino | Curva solución $y(x)$ |

En álgebra la incógnita es un número. Aquí la incógnita es una función.

## 2. Ejemplo completo

```math
\frac{dy}{dx} = -xy, \qquad y(0) = 2
```

**Paso 1. Separa** las $y$ de las $x$ (con $y \neq 0$):

```math
\frac{1}{y} dy = -x dx
```

**Paso 2. Integra** ambos lados:

```math
\ln|y| = -\frac{x^2}{2} + K
```

**Paso 3. Despeja** $y$. Esta es la solución general:

```math
y = Ce^{-x^2/2}
```

**Paso 4. Usa el punto** $(0, 2)$ para hallar $C$:

```math
2 = Ce^{0} \Rightarrow C = 2 \Rightarrow y = 2e^{-x^2/2}
```

**Paso 5. Comprueba** derivando:

```math
y' = 2e^{-x^2/2} \cdot (-x) = -xy
```

## 3. Qué método usar

Revísalos en este orden y usa el primero que encaje.

| Si se ve así | Método | Primer paso |
|---|---|---|
| $y' = g(x)$ | Integración directa | Integra |
| $y' = g(x)h(y)$ | Separables | $\frac{dy}{h(y)} = g(x)dx$ |
| $y' + P(x)y = Q(x)$ | Factor integrante | $\mu = e^{\int P dx}$ |
| $M dx + N dy = 0$ con $M_y = N_x$ | Exacta | Busca $F$ con $F_x = M$ y $F_y = N$ |
| $y' + P(x)y = Q(x)y^n$ | Bernoulli | $v = y^{1-n}$ |
| $ay'' + by' + cy = 0$ | Ecuación característica | $ar^2 + br + c = 0$ |

## 4. Los puntos de la curva

| Punto | Cómo lo hallas | En $y = 2e^{-x^2/2}$ |
|---|---|---|
| Inicial | Te lo dan; fija $C$ | $(0, 2)$ |
| Máximo o mínimo | $y' = 0$ y cambia de signo | Máximo en $(0, 2)$ |
| Inflexión | $y'' = 0$ y cambia de signo | $(-1, 1.21)$ y $(1, 1.21)$ |
| Equilibrio (es una recta) | $y' = 0$ para todo $x$ | La recta $y = 0$, que es otra solución |

Para dibujar la curva a mano:

1. Calcula $y'$ en varios puntos. Por ejemplo, en $(1, 1)$ da $-1$.
2. Dibuja una rayita con esa pendiente en cada punto.
3. Marca el punto inicial.
4. Traza la curva siguiendo las rayitas, hacia ambos lados.

## 5. En GeoGebra

Copia las líneas de `geogebra.txt` una por una en la barra de entrada. Después arrastra el punto `A` para ver cómo cambia la solución.

| Inglés | Español |
|---|---|
| `SlopeField` | `CampoDirecciones` |
| `SolveODE` | `ResuelveEDO` |

## 6. En Python

```bash
pip install -r requirements.txt
python campo.py
```

El programa crea `campo.png` y muestra el error entre la solución numérica (Runge-Kutta 4) y la exacta. Para probar otra ecuación, cambia `f` y `exacta` en `campo.py`.

## 7. Ejercicio

Resuelve $y' = 2xy$ con $y(0) = 3$. Halla la solución y comprueba tu respuesta derivando. En la guía completa hay 11 ejercicios más, todos con solución.

## Fuentes

- [GeoGebra: SlopeField](https://geogebra.github.io/docs/manual/en/commands/SlopeField)
- [GeoGebra: SolveODE](https://geogebra.github.io/docs/manual/en/commands/SolveODE)
