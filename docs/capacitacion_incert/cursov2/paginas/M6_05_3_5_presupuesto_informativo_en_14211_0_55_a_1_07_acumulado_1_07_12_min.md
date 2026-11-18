# M6 — Página 05 — 3.5 Presupuesto informativo EN 14211 — 0:55 a 1:07; acumulado 1:07 (12 min)

- **Sesión:** M6
- **Fuente:** [`modulos/M6_no_nox_quimioluminiscencia.md`](../modulos/M6_no_nox_quimioluminiscencia.md)
- **Tipo:** página/diapositiva del libreto

## Libreto

### 3.5 Presupuesto informativo EN 14211 — 0:55 a 1:07; acumulado 1:07 (12 min)

Los anexos F/G de BS EN 14211:2012 son informativos. La combinación de laboratorio E.3 contiene \(2u_{r,z}^2+2u_{r,lh}^2\) y \(u_{EC}^2\). Tras laboratorio/campo, E.5 sustituye el término al nivel por \(u_{r,C}^2\), con \(u_{r,C}=\max(\sqrt2u_{r,lh},u_{r,f})\), y añade derivas; no suma ambas precisiones. F.2 usa influencias reales del sitio y añade gas cero; mantiene \(2u_{r,z}^2\). Presupuesto del **analizador**: gas/patrón es una entrada, no un presupuesto propio del patrón. No superponerlo al modelo diferencial si se cuentan los mismos efectos.

F.4 publica, a \(l_h=104\) nmol/mol y promedio horario: Σu²=30.4 (nmol/mol)², u_c=5.5 nmol/mol y W=10.6 %; U=2u_c=11.0 nmol/mol se calcula aquí. G.4 evalúa \(l_a=21\) nmol/mol, con 7884 horas válidas y cuatro calibraciones anuales: cambia nivel y horizonte, no solo divisor.

| Componente/supuesto del analizador | F: horario | G: anual |
|---|---|---|
| Repetibilidad y reproducibilidad | Datos de laboratorio/campo; selección del mayor al nivel | Reducción de términos aleatorios según G.3 y horas válidas, no de sesgos compartidos ni de toda la incertidumbre |
| Promediación instrumental, gas de calibración y convertidor | u=2.70, 2.08 y 2.08 nmol/mol | u=0.55, 0.42 y 0.42 nmol/mol: se recalculan a 21 nmol/mol, no se dividen por √7884 |
| Deriva, cero e interferencias | Condiciones y calibraciones del periodo | Deriva según G.22–G.23; gas cero sigue en 0.60 y H₂O pasa de 0.249 a 0.50 nmol/mol: no todo disminuye |

G.1 demuestra aptitud para un objetivo de desempeño bajo los supuestos del ejemplo; puede diferir de la incertidumbre de un promedio anual real. Este requiere registros propios de disponibilidad, dependencias, condiciones y calibraciones. No copiar el presupuesto como incertidumbre del equipo local.

Interferentes distintos de H₂O se agrupan por signo y se conserva el grupo de mayor magnitud. H₂O va aparte; en F.4 domina CO₂, no NH₃, dentro del grupo restante.

Las filas mostradas son las u de F.4 redondeadas; su suma no reproduce exactamente el total publicado, por lo que se adopta el valor de la norma. Dominan reproducibilidad, promediación, convertidor y gas de calibración; fuentes: `BS EN 14211_2012.pdf`, F.4, p. física 90.

La comparación con 15 % pertenece al contexto europeo del ejemplo, no a un criterio colombiano universal; F/G no imponen obligaciones locales.

**Referencias verificadas:** `BS EN 14211_2012.pdf`, Annex A, pp. físicas 55–56; E.3, pp. 66–68 (ecuación E.3 en p. 68); E.5/E.29, pp. 77–79; F.1–F.3, pp. 83–89; F.4, p. 90; G.1–G.3, pp. 91–93 y 98–100; G.4, p. 100. Cifras de los ejemplos, no del analizador propio.
