# Revisión de código — generador de memoria M5

Revisor: agente de revisión (Haiku). Alcance: `_orquestacion/generar_memoria_M5.py` contra `_orquestacion/diseno_memoria_M5.md`, `modulos/soluciones/SOL_M5.md` y `_orquestacion/BRIEF.md`. Solo se editó el generador y se regeneró `memoria_calculo_M5.xlsx`. No hubo commits ni cambios en SOL, CSV ni otros archivos.

## Resultado

- Ejecución: `python3 -I _orquestacion/generar_memoria_M5.py` termina con código 0 y valida ZIP y XML de todas las partes.
- Recalculación independiente: se copió el libro sin cachés y LibreOffice (headless) lo recalculó. Las 629 fórmulas coinciden con la caché del generador (0 diferencias). Antes de la revisión había 24 diferencias (ver defecto 1).
- Sin errores de hoja (`#REF!`, `#DIV/0!`, `Err:`) tras recalcular.
- Controles: Conformidad E8 = `CONFORME`. Todos los controles técnicos de Auditoria E7:E11 = `OK`. Auditoria E2:E6 = `REVISAR` (avisos documentales deliberados, no alteran la decisión).
- Valores de referencia: máx bajo 1.129671; máx alto 0.00873963; m por ciclo 0.991209/0.995917/0.992973; b 0.593923/0.206211/0.856651; s_res 0.368146/0.360195/0.522569; s_m 0.002378; s_b 0.327215; global m 0.993370, b 0.552141, s 0.453232; cero post−prev ciclo 3 = −0.63; EN r_max 0.00235886767. Todos coinciden con el BRIEF y el diseño.

## Defectos corregidos

1. **Caché incoherente en `Datos!Z2:Z25`** (theta origen centrado). La caché era X en vez de X − media(X). La fórmula es correcta; la caché no. Se corrigió (`'Z': p['x']-meanx`). Era el único desajuste entre caché y recálculo.
2. **Cachés fijas en controles de Conformidad.** `E8` estaba fijada a `CONFORME`, `F2:F8` a `OK`, y `E4:E5` solo comprobaban el mínimo al calcular la caché (la fórmula comprueba mínimo y máximo). Ahora todas se calculan con la misma regla que la fórmula (`estados`, `q_status`, `conf`).
3. **Cachés fijas en Auditoria E7:E11.** Ahora se calculan (`aud_ok`) a partir de los datos y las cachés de las hojas referenciadas.
4. **Caché de GUM en Contrastes B13:B14.** Ambas usaban la varianza del origen centrado. Ahora cada una usa la de su origen (`gum_u`).
5. **Formato condicional ausente.** El diseño exige `REVISAR` y `NO CONFORME` en naranja/rojo sobre celdas de control. Se añadieron `conditionalFormatting` por hoja (Datos Q, Ciclos S:V, Estabilidad E, Global E, Niveles_EN H, Contrastes E, Conformidad E:F, Auditoria E) y el `dxf` correspondiente en `styles.xml`.
6. **Estilo 4 (control) sin negrita.** El diseño pide negrita. Se añadió una fuente Calibri 11 negrita en color oscuro (`fonts count=3`).
7. **Alturas de fila.** Las filas de texto usaban 24 pt; el diseño pide 64 pt (README 76 pt). Ahora: Auditoria 2:11, Cobertura 2:5 y Conformidad 8 en 64 pt; README 76 pt; el resto 24 pt.
8. **Estilos de celda en Global y Contrastes.** `Global!B6` debía ser estilo 10 y `B7:B8` estilo 12 (estaban en 3). `Contrastes!C7` y `C15` debían ser estilo 8 (porcentaje de referencia). Corregido.
9. **Fuente/alcance genérica.** Estabilidad, Global y Contrastes repetían "SOL §2/§7; reproducción independiente". Ahora cada fila indica su fuente según el diseño (p. ej. "SOL §2 paso 1", "SOL §2 paso 3", "SOL §7").
10. **Encabezado con error tipográfico.** `abs(residuo global` pasa a `abs(residuo global)` en Datos X1.
11. **Ancho de columna.** `Datos!Q` tenía 18 en vez de 13 (diseño). Corregido.
12. **Precisión de cachés.** Los números se escribían con `.15g` (15 cifras). Ahora `repr(float)`, de precisión completa como pide el diseño.
13. **Filtros sin nombre definido.** Se añadieron `_xlnm._FilterDatabase` para Datos (A1:Z25) y Auditoria (A1:F11), como hace Excel al guardar.
14. **Código muerto y restos.** Se eliminaron `tab()` (no se llamaba y contenía expresiones `if False`), `setv`, `vals`, una línea `pass`, una expresión `if False` en `Sheet.xml`, el bucle que reescribía A1 y el `import sys` no usado. `formula.lstrip("=")` pasa a `formula[1:]`, que es exactamente lo que pide el diseño (solo el `=` inicial).

## Verificación de los defectos no corregidos en el generador (solo en copias temporales)

El diseño §13.6 pide pruebas de sensibilidad. El generador no las ejecuta, así que se hicieron sobre copias en `/tmp`, sin tocar el entregable:

- Punto fuera de límite (Datos!F3, nivel 20, +2 nmol/mol): Datos Q3 = `REVISAR`, Conformidad E2 = `REVISAR`, E8 = `NO CONFORME`. Correcto.
- Límite activo `Parametros!B14` igual al valor sin redondear de `Estabilidad!B3` (criterio estricto): E6 = `REVISAR`, E8 = `NO CONFORME`. Correcto.
- Cambio de lectura en Datos!F8 (+5 nmol/mol): la decisión cambia por E6 (la dispersión de pendientes supera 0.0075). Correcto.
- Referencias SOL constantes: al alterar Datos, `Contrastes!C6` sigue en −1.361675 y `Contrastes!E6` pasa a `REVISAR`. Las referencias no se actualizan solas. Correcto.

## Pendientes (no corregidos)

1. **Contradicción de diseño en Conformidad C:D.** El diseño §1 y §9 llama a los límites "evidencia congelada" (gris), pero el §9 pide estilo 2 (amarillo, editable). La decisión usa `Parametros`, así que editar C:D en amarillo no cambia nada, salvo que Auditoria E9 avisa. Implementado tal como indica el §9. Se recomienda decidir: pasar C:D a gris (estilo 5/8) o mantenerlos amarillos y advertirlo en README. Requiere decisión del orquestador.
2. **Estilo de fondo de la caché de texto.** El estilo 0 usa fondo sin relleno; el diseño pide `FFFFFFFF`. Visualmente equivalente; no se cambió.
3. **Auditoria D7** dice "Validar además la secuencia nominal completa", que es una instrucción para el generador y no un texto de usuario. La validación ya la hace `load_data()`. Conviene reescribir ese texto para el lector.
4. **Legibilidad del script.** `main()` tiene líneas muy largas (tablas de fórmulas en una sola línea). Funcionalmente correcto; no se reestructuró por alcance.
5. **No inspeccionado visualmente.** La apariencia (colores, negrita, formato condicional) se verificó en XML y con la recalculación de LibreOffice, no abriendo el libro en Excel.
