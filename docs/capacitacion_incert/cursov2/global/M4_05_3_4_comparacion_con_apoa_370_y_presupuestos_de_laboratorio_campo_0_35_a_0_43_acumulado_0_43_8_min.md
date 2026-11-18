# M4 — Página 05 — 3.4 Comparación con APOA-370 y presupuestos de laboratorio/campo — 0:35 a 0:43; acumulado 0:43 (8 min)

- **Sesión:** M4
- **Fuente:** [`modulos/M4_presupuesto_analizador.md`](../modulos/M4_presupuesto_analizador.md)
- **Tipo:** página/diapositiva del libreto

## Libreto

### 3.4 Comparación con APOA-370 y presupuestos de laboratorio/campo — 0:35 a 0:43; acumulado 0:43 (8 min)

**Idea fuerza:** la comparación solo es válida entre componentes homólogos bajo igual escala, periodo y condición de operación.

**Guion dictable:**

“El APOA-370 declara sensibilidad mínima 0.5 nmol/mol a dos sigma para intervalos ≤0.2 µmol/mol; reproducibilidad y linealidad ±1 % de escala completa; y derivas de cero/span ±1 % por día y ±2 % por semana, sobre escala completa. A FS 200 nmol/mol, 1 % es un límite de 2 nmol/mol; dos sigma se divide por dos si se acepta la interpretación normal. No formamos un total: faltan condiciones y revisión de solapamientos.”

“Las interferencias declaradas son humedad al 2.5 %, ±2.5 nmol/mol; tolueno a 1 µmol/mol, ±2.5 nmol/mol; SO₂ a 0.2 µmol/mol, ±4 % FS. Como la lista genérica de QUAM App. G, son comprobaciones de pertinencia, no filas que se suman automáticamente.”

“Ahora sí cotejamos el PDF EN 14625:2012. F.2 conserva el enfoque de laboratorio de E.5, pero usa influencias reales cuando es posible y considera reproducibilidad de campo, deriva y aire cero. Se selecciona la mayor entre repetibilidad al nivel y reproducibilidad: no se suman ambas. F/G son anexos informativos.”

| Qué cambia | F: horario, 120 nmol/mol | G: 8 h, 60 nmol/mol |
|---|---|---|
| Datos y aleatoriedad | Condiciones del sitio y evaluación horaria | G.4 usa 6 horas válidas; repetibilidad/reproducibilidad se reducen según G.3, bajo sus supuestos, no por contar lecturas correlacionadas |
| Nivel y respuesta | Promediación instrumental, falta de ajuste, influencias, gas y puertos al nivel horario | Se recalculan al nuevo nivel; promediación instrumental no es ruido dividido por √6 |
| Persistencia | Deriva de cero y gas cero presentes | Siguen presentes: en ambas tablas, u=0.32 y 0.60 nmol/mol; la deriva span depende del nivel, no desaparece al promediar |

“G.1 demuestra aptitud para un objetivo de desempeño bajo los supuestos del ejemplo; no evalúa automáticamente cada promedio real de 8 h. Hay que revisar horas válidas, dependencias, condiciones y calibración propias. No copiamos esos presupuestos como incertidumbre de nuestro equipo ni convertimos el objetivo europeo en obligación local. Para la matriz compacta de qué estimar y qué evidencia reunir en un analizador O₃, consulte el handout teórico GUM–O₃, sección «Qué estimar en un analizador de O₃».”

La tabla de `plantilla_presupuesto.R` enumera el caso EN de laboratorio con valores reconstruidos didácticos; la evaluación de campo requiere sustituirlos por evidencia del sitio y no es el presupuesto del 49i ni del patrón de transferencia.

**Pregunta de representatividad, dentro del bloque:** ¿un presupuesto de O₃ en celda, aire seco y promedio de 60 s demuestra la incertidumbre de la concentración en el lugar y periodo ambiental de interés? Distinga frontera instrumental, línea externa y cobertura espacial/temporal; más repeticiones en celda no resuelven esas diferencias. Respuesta en `SOL_M4.md`, §2.6.

**Referencias:** HORIBA, *APOA-370 Operation Manual*, §10.2, p. impresa 92/PDF 104 (referencia existente). Contraste verificado en `BS EN 14625_2012.pdf`: F.1–F.2, p. física 77; F.4, p. 84; G.1–G.3, pp. 85–87; G.3, ecuaciones G.17–G.22, pp. 92–93; G.4, p. 94.
