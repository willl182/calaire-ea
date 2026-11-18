# Memoria de cálculo — Módulo 2

## Sensibilidad de la fracción molar de ozono a temperatura y presión

**Curso:** Capacitación en incertidumbre de medición — curso v2  
**Módulo:** M2 — Modelo de medición: fotometría UV y Beer–Lambert  
**Magnitud de salida:** fracción molar de O₃, (x), expresada en nmol/mol

## 1. Objetivo

Calcular los coeficientes de sensibilidad de la fracción molar respecto de la temperatura y la presión, obtener sus contribuciones estándar a la incertidumbre y comparar ambas contribuciones en la unidad del mensurando.

## 2. Datos de entrada

| Magnitud | Símbolo | Valor | Unidad |
|---|---:|---:|---|
| Fracción molar | (x) | 100 | nmol/mol |
| Temperatura absoluta | (T) | 298.15 | K |
| Presión absoluta | (P) | 101.325 | kPa |
| Incertidumbre estándar de temperatura | (u(T)) | 0.15 | K |
| Incertidumbre estándar de presión | (u(P)) | 0.05 | kPa |

La temperatura se emplea en kelvin y la presión debe ser absoluta.

## 3. Modelo de medición

Para la fotometría UV, el modelo físico de Beer–Lambert puede expresarse como

\[
x=-\frac{k_B T\ln(D)}{\sigma L P},
\]

donde (D=I/I_0) es la transmitancia, (k_B) la constante de Boltzmann, (σ) la sección eficaz de absorción, (L) la longitud óptica efectiva, (T) la temperatura termodinámica y (P) la presión absoluta.

Para el ejercicio se usa la forma equivalente de las sensibilidades en función del resultado (x):

\[
c_T=\frac{\partial x}{\partial T}=\frac{x}{T},
\qquad
c_P=\frac{\partial x}{\partial P}=-\frac{x}{P}.
\]

La contribución estándar de cada entrada es:

\[
u_i(x)=|c_i|u(q_i).
\]

## 4. Cálculo del coeficiente de sensibilidad de la temperatura

\[
c_T=\frac{x}{T}
=\frac{100\ \mathrm{nmol/mol}}{298.15\ \mathrm{K}}
=0.33540\ \mathrm{nmol\ mol^{-1}\ K^{-1}}.
\]

Por tanto,

\[
\boxed{c_T=+0.335\ \mathrm{nmol\ mol^{-1}\ K^{-1}}}
\]

El signo positivo indica que, manteniendo constantes las demás entradas, un aumento de temperatura produce un aumento del valor calculado de (x).

## 5. Cálculo del coeficiente de sensibilidad de la presión

\[
c_P=-\frac{x}{P}
=-\frac{100\ \mathrm{nmol/mol}}{101.325\ \mathrm{kPa}}
=-0.98692\ \mathrm{nmol\ mol^{-1}\ kPa^{-1}}.
\]

Por tanto,

\[
\boxed{c_P=-0.987\ \mathrm{nmol\ mol^{-1}\ kPa^{-1}}}
\]

El signo negativo indica que, manteniendo constantes las demás entradas, un aumento de presión produce una disminución del valor calculado de (x), porque la presión aparece en el denominador del modelo.

## 6. Contribución estándar de la temperatura

\[
u_T(x)=|c_T|u(T)
\]

\[
u_T(x)=
\left|0.33540\ \mathrm{nmol\ mol^{-1}\ K^{-1}}\right|
(0.15\ \mathrm{K})
=0.05031\ \mathrm{nmol/mol}.
\]

\[
\boxed{u_T(x)=0.0503\ \mathrm{nmol/mol}}
\]

## 7. Contribución estándar de la presión

\[
u_P(x)=|c_P|u(P)
\]

\[
u_P(x)=
\left|-0.98692\ \mathrm{nmol\ mol^{-1}\ kPa^{-1}}\right|
(0.05\ \mathrm{kPa})
=0.04935\ \mathrm{nmol/mol}.
\]

\[
\boxed{u_P(x)=0.0494\ \mathrm{nmol/mol}}
\]

El signo de (c_P) no se conserva en la contribución de incertidumbre: la contribución estándar es una magnitud no negativa.

## 8. Comparación

| Fuente | Coeficiente de sensibilidad | Incertidumbre de entrada | Contribución estándar |
|---|---:|---:|---:|
| Temperatura | (+0.33540\ \mathrm{nmol\ mol^{-1}\ K^{-1}}) | (0.15\ \mathrm{K}) | (0.05031\ \mathrm{nmol/mol}) |
| Presión | (-0.98692\ \mathrm{nmol\ mol^{-1}\ kPa^{-1}}) | (0.05\ \mathrm{kPa}) | (0.04935\ \mathrm{nmol/mol}) |

La temperatura produce la contribución ligeramente mayor:

\[
0.05031-0.04935=0.00096\ \mathrm{nmol/mol}.
\]

La razón entre contribuciones es:

\[
\frac{u_T(x)}{u_P(x)}=1.0195.
\]

Por tanto, la contribución de temperatura es aproximadamente un 2 % mayor. La diferencia no es relevante para este ejemplo: ambas contribuciones son prácticamente iguales. No es correcto comparar directamente (0.15\ \mathrm{K}) con (0.05\ \mathrm{kPa}), porque están expresadas en unidades distintas; la comparación válida se realiza después de aplicar los coeficientes de sensibilidad.

## 9. Especificación del mensurando

Una especificación completa y coherente es:

> Fracción molar de O₃ en aire seco dentro de la celda fotométrica, atribuida al volumen óptico efectivo, expresada en nmol/mol, obtenida mediante el modelo de Beer–Lambert con temperatura y presión medidas y promediada durante el intervalo definido por el procedimiento. La línea y el filtro aguas arriba quedan excluidos del mensurando fotométrico; el acondicionamiento interno pertinente queda incluido. La representatividad espacial y temporal del aire ambiente queda excluida.

## 10. Representatividad de temperatura y presión

Los valores de (T) y (P) deben representar las condiciones reales del gas en la región pertinente de la celda, no únicamente la indicación de un sensor ubicado en un punto no representativo.

Debe conservarse evidencia de:

- calibración y resolución de los sensores;
- ubicación de los puntos de medición;
- estabilidad durante el intervalo de medida;
- diferencia entre la lectura del sensor y las condiciones efectivas dentro de la celda;
- uso de presión absoluta y consideración de posibles caídas de presión.

Si solo está documentada la lectura del sensor, la diferencia sensor–gas debe registrarse como vacío de información o como una componente adicional del modelo, según la evidencia disponible.

## 11. Fuente adicional no explícita en la ecuación básica

Una fuente posible es la pérdida residual de ozono en la línea de transporte. Si pertenece al mensurando y existe evidencia para cuantificarla, puede incorporarse como un factor de corrección:

\[
x_{\mathrm{resultado}}=x_{\mathrm{BL}}f_{\mathrm{línea}}.
\]

El factor nominal debe ser cercano a uno y su incertidumbre debe incluirse en el presupuesto. No debe añadirse si la línea está fuera del mensurando o si el mismo efecto ya está incluido en otra estimación, para evitar doble conteo. También podrían modelarse, si corresponde, un factor residual de humedad (f_h) o una corrección aditiva de cero (b_0).

## 12. Resultado final

\[
\boxed{
c_T=+0.335\ \mathrm{nmol\ mol^{-1}\ K^{-1}},
\quad
c_P=-0.987\ \mathrm{nmol\ mol^{-1}\ kPa^{-1}}
}
\]

\[
\boxed{
u_T(x)=0.0503\ \mathrm{nmol/mol},
\quad
u_P(x)=0.0494\ \mathrm{nmol/mol}
}
\]

La temperatura incrementa el resultado calculado y la presión lo reduce. Sus contribuciones estándar son prácticamente iguales, con una diferencia aproximada de (0.0010\ \mathrm{nmol/mol}).

## 13. Referencias internas

- `modulos/M2_modelo_medicion.md`, sección 4, ejercicio y datos de entrada.
- `modulos/soluciones/SOL_M2.md`, solución de referencia del ejercicio.
- `paginas/M2_02_3_2_subbloque_2_modelo_de_fraccion_molar_y_condiciones_fisicas_1021_min_acumulado_21_min.md`.
- `paginas/M2_03_3_3_coeficientes_de_sensibilidad_2129_min_acumulado_29_min.md`.
