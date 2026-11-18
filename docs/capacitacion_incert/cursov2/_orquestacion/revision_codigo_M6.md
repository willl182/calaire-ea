# Revisión de código — generar_memoria_M6.py

Revisor: agente de revisión de código (Haiku 5.5). Alcance: `_orquestacion/generar_memoria_M6.py` contra `_orquestacion/diseno_memoria_M6.md`, `modulos/soluciones/SOL_M6.md` y `modulos/soluciones/SOL_M6_TipoB_NOx.md`. No se hicieron commits ni se editaron otros archivos. El verificador auxiliar está en `/tmp/revision_M6/`, fuera del proyecto.

## Verificación realizada

- Ejecución: `python3 -I _orquestacion/generar_memoria_M6.py` (sin errores). Salida: `memoria_calculo_M6.xlsx`, 9 hojas.
- XML: las 14 partes del paquete se parsean como XML bien formado.
- Recálculo independiente: se copió el libro quitando las cachés `<v>` de las fórmulas y se recalculó con LibreOffice (`soffice --headless`). Las 279 fórmulas dan el mismo resultado que la caché de Python (0 discrepancias).
- Controles tras recálculo: 65 `OK`, 13 `REVISAR`. Doce son los de Auditoría, que son intencionales según el diseño. El decimotercero es Comparativa L20 (ver pendiente P1).
- Dependencias: solo biblioteca estándar (`csv`, `math`, `os`, `re`, `zipfile`, `xml.sax.saxutils`).
- Cifras de D6 (18.45 / 42.43 / 45.13) comprobadas en `datasets/dataset_nox_metadata.md`.
- No se pudo abrir el libro en Excel. La comprobación de estilos y altura de filas se hizo solo leyendo el XML; no hay captura visual.

## Defectos corregidos en el script

1. **Controles con constantes en lugar de referencias (crítico).** `ctrl()` escribía los números dentro de la fórmula (`IF(ABS(0.4425-0.4425)<=0.0001,...)`), en vez de `=IF(ABS(B2-C2)<=D2,"OK","REVISAR")` que pide el diseño. Afectaba a 47 controles (GPT_Ajustes, Linea T, Covarianza, Anexo_F, TipoB_NOx y Comparativa). Ahora `ctrl()` recibe coordenadas y toma la caché de la propia hoja.
2. **Comparativa, fila 18.** La cabecera de la tabla de resultados repetía las 13 cabeceras de detalle. Ahora usa `Modelo | Suma varianzas | uc | U | W | … | uc SOL | tol uc | Control uc | Alcance`, como indica el diseño.
3. **Formato condicional inexistente.** El `dxf` de REVISAR estaba definido pero nunca se aplicaba. Se añade `conditionalFormatting` (cellIs = "REVISAR") a todas las hojas. Además el relleno del `dxf` usaba `fgColor`; en un `dxf` Excel toma el color de `bgColor`, así que se corrigió.
4. **Estilo 4 (control texto) sin negrita.** Se añade una fuente negrita oscura y se asigna al estilo 4, como pide el diseño.
5. **Linea, columna U (cambio calculado).** Usaba estilo 3 (decimal); el diseño pide estilo 7 (porcentaje). Corregido.
6. **Decisiones de Linea (W2:W4).** La caché era siempre el texto de decisión, sin evaluar la condición. Ahora la caché depende de `N <= O` o `N > O` según la fila.
7. **README, columna «Tema».** Contenía los números de fila, no el tema. Ahora el tema se separa del texto (`Propósito`, `Fuentes`…).
8. **Autofiltro de GPT_Datos ausente.** Es una tabla de datos (diseño: autofiltro en tablas de datos). Se añade `A1:AE16` con su `_xlnm._FilterDatabase`; también se añade el nombre definido para Linea.
9. **Anchos y alturas.** Solo se fijaban algunos anchos y ninguna altura de fila. Ahora: ancho por defecto 32 (columna A) y 16 (resto) salvo lo indicado; altura de cabecera ≥30 pt y altura estimada por fila según el texto ajustado (Excel no la recalcula al abrir).
10. **Verificación de columnas del CSV.** El diseño exige verificar nombres de columna; el script usaba índices sin comprobarlos. Se añade `check_cols()` para las columnas usadas en fórmulas (GPT y Linea).
11. **Código muerto y limpieza.** Eliminados: import `ElementTree` sin uso, bucle con `pass` y lista de expresiones no usada (Covarianza), `s.headers if False else None` (TipoB), control redundante que se sobrescribía (TipoB Q), y `s.row` de cabecera equivocada (Comparativa).

Comprobaciones de referencias: todas las fórmulas revisadas apuntan a las columnas esperadas (Z/AA/AB/AC/AD/AE de GPT; F+G, M/L, N/O de Linea; B…D de Covarianza; I/J/K/O/P de TipoB; C/J/K de Comparativa). Se verificó con las cabeceras reales de los CSV.

## Pendientes (decisión del responsable)

- **P1. Comparativa L20 (42i): REVISAR.** Con los divisores exactos, uc = √3.57 = 1.8894, mientras que el SOL da 1.890. La diferencia (0.00056) supera la tolerancia de 0.0005 del diseño. El SOL redondea u_i intermedios (0.231; 1.155), así que su 1.890 es un artefacto de redondeo. No lo corregí: el brief pide señalar, no corregir el SOL. La nota de M20 ya lo explica. Opciones: (a) dejar REVISAR como señal documentada; (b) ampliar la tolerancia a 0.001 con justificación escrita. Esto contradice la comprobación 2 del diseño («controles en origen deben dar OK»), por lo que queda para decidir.
- **P2. Formato de tolerancias pequeñas.** El estilo 8 usa `0.0000`, así que tolerancias como 0.00001 o 0.000001 (Covarianza, GPT_Ajustes m, Anexo_F, TipoB P15) se ven como `0.0000`. El valor almacenado es correcto, pero la vista engaña. Propuesta: añadir un formato `0.000000` para tolerancias.
- **P3. Auditoría, filas sin «Acción».** DOBLE_CONTEO, DOCUMENTAL y ALCANCE tienen la última columna vacía porque el texto del diseño tiene solo tres cláusulas para cuatro columnas. Hay que decidir el reparto de contenido.
- **P4. Linea V con tolerancia literal.** `IF(ABS(U-N)<=0.000001,…)` sigue el diseño literal, pero incumple la regla de «tolerancia en celda». Mantengo lo que dice el diseño; si se quiere uniformidad, hay que añadir una celda de tolerancia.
- **P5. Nota larga en TipoB D2.** La nota de la celda D2 cae en una columna estrecha y eleva la altura de la fila 2. Es estético; conviene moverla a una celda más ancha o acortarla.
- **P6. Altura de filas sin prueba visual.** La altura estimada no se ha comprobado en Excel ni en una captura de LibreOffice.

## Estado

El script corregido genera el libro sin errores, con cachés coherentes con el recálculo y referencias de control en celdas. La única discrepancia numérica frente al SOL es P1, que queda señalada y no oculta.
