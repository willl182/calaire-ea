# M6 — Página 02 — 3.2 Modelo, convertidor y covarianza — 0:12 a 0:27; acumulado 0:27 (15 min)

- **Sesión:** M6
- **Fuente:** [`modulos/M6_no_nox_quimioluminiscencia.md`](../modulos/M6_no_nox_quimioluminiscencia.md)
- **Tipo:** página/diapositiva del libreto

## Libreto

### 3.2 Modelo, convertidor y covarianza — 0:12 a 0:27; acumulado 0:27 (15 min)

Modelo mínimo:

\[
c_{NO_2}=c_{NO_x}-c_{NO}.
\]

Modelo didáctico corregido:

\[
c_{NO_2}=\frac{c_{NO_x}-c_{NO}}{\eta_c}.
\]

Antes de aplicarlo, verificar arquitectura y software: si instrumento ya corrige eficiencia, dividir otra vez genera doble corrección.

Coeficientes de sensibilidad:

\[
\frac{\partial c_{NO_2}}{\partial c_{NO_x}}=1/\eta_c,\quad
\frac{\partial c_{NO_2}}{\partial c_{NO}}=-1/\eta_c,\quad
\frac{\partial c_{NO_2}}{\partial\eta_c}=-\frac{c_{NO_x}-c_{NO}}{\eta_c^2}.
\]

Propagación, suponiendo eficiencia independiente de los canales (si no, añadir sus términos cruzados):

\[
u^2(c_{NO_2})=\frac{u^2(c_{NO_x})+u^2(c_{NO})-2\operatorname{cov}(c_{NO_x},c_{NO})}{\eta_c^2}
+\left(\frac{c_{NO_x}-c_{NO}}{\eta_c^2}\right)^2u^2(\eta_c).
\]

Covarianza positiva reduce varianza de diferencia por los signos opuestos. No asumir independencia ni correlación sin evidencia. EN 14211, E.3, incluye \(2u_{r,z}^2+2u_{r,lh}^2\) por ambas mediciones NO/NOₓ y \(u_{EC}^2\) por convertidor (PDF pp. físicas 66–68). Es otra formulación: no añadir de nuevo esas precisiones ni \(u_{EC}\) si ya se propagaron los mismos efectos mediante canales/covarianza y \(u(\eta_c)\). Lista completa de componentes: [handout NOx, «Qué estimar en un analizador NOx»](../handout/handout_no_nox.md).

- **Eficiencia:** fracción de NO₂ convertida.
- **Selectividad:** capacidad de evitar respuesta por HNO₃, HONO, PAN, NH₃ y otros NOy.
- **Estabilidad:** cambio con temperatura, edad, contaminación y matriz.

EN 14211:2012 distingue capacidad mínima de convertidor, criterio de aprobación y corrección en intervalo intermedio; verificar cláusula y edición aplicables antes de convertir esos valores en regla local. Método EPA de 2002 usa criterio histórico distinto; no mezclar contextos.
