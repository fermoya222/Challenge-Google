# Modelo Matemático Explicable: Clasificador de Prioridad

**Objetivo:** El agente de IA utiliza un modelo de clasificación binaria para determinar si una solicitud de usuario es de **ALTA PRIORIDAD (1)** o **BAJA PRIORIDAD (0)**.

**Modelo Base:** Regresión Logística (Logistic Regression).

**Justificación de la Elección:** La Regresión Logística, aunque es un modelo lineal, es altamente **interpretable** y explicable, cumpliendo con el requisito principal de la Etapa 4. Permite cuantificar la probabilidad de que una entrada pertenezca a una clase.

**Ecuación Fundamental (Función Sigmoide):**

La Regresión Logística utiliza la función sigmoide ($\sigma$) para mapear una puntuación lineal a una probabilidad entre 0 y 1.

$$P(y=1|x) = \sigma(z) = \frac{1}{1 + e^{-z}}$$

Donde:
* $P(y=1|x)$: Es la probabilidad de que la prioridad sea Alta (clase 1) dado el vector de entrada $x$.
* $z$: Es la puntuación lineal (el resultado de la regresión lineal).

**Puntuación Lineal ($z$):**
La puntuación $z$ se calcula como una combinación lineal de las características de entrada ($x$) y sus pesos ($w$):

$$z = w_0 + w_1x_1 + w_2x_2 + \dots + w_nx_n$$

* $w_0$: Es el sesgo (*bias*).
* $w_i$: Son los pesos (importancia) asignados a cada característica ($x_i$). En nuestra implementación, $x_i$ representa la presencia o frecuencia de palabras clave de alta prioridad.