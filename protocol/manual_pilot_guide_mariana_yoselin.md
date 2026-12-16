# Guía Operativa de Tamizaje Manual (Plan Piloto y Screening) — Mariana y Yoselin

**Archivos oficiales de trabajo (copias privadas e independientes):**
- `data/Futsal screening – Mariana.xlsx` (100 registros en `Pilot` + 1,935 en `Screening`)
- `data/Futsal screening – Yoselin.xlsx` (100 registros en `Pilot` + 1,935 en `Screening`)

**Estado actual (diciembre 2026):** **300 / 3,125 registros únicos (9.6%) ya tamizados** en `data/Futsal screening – Mariana y Yoselyn completo.xlsx` (**100/100 del piloto original completados + 200 de ola inicial de cribado**, con **0 errores de codificación**: `154 Include [68 FT-*, 86 ABS-other]`, `56 Maybe` con nota explicativa y `90 Exclude`; restan **2,825 registros pendientes**). Para calcular $\kappa$ de Cohen y PABAK previo al consenso, archivar también las copias individuales cegadas previas a la reunión.

### Reglas de adjudicación para los 56 registros `Maybe` antes de continuar con los 2,825 restantes
La auditoría automatizada exportó los 56 casos dudosos en `data/outputs/pilot_maybe_adjudication_queue.xlsx`, agrupados en cinco fronteras operativas que deben consensuarse antes de proseguir:
1. **Juego real vs. ejercicios aislados / pruebas técnicas (`n = 19`, 33.9%):** excluir pruebas de laboratorio o ejercicios cerrados sin oposición; incluir solo si validan desempeño en partido real o entrenamiento con juego condicionado.
2. **Herramientas de transmisión / VR / espectadores (`n = 11`, 19.6%):** excluir si solo optimizan selección de cámara, comentarios o interfaz de espectador sin extraer eventos tácticos ni trayectorias de rendimiento.
3. **Fronteras específicas de futsal (`n = 10`, 17.9%):** incluir encuestas/entrevistas únicamente cuando definan variables tácticas formales de futsal (ej., `N10` Méndez-Domínguez et al., 2017); excluir seguimiento exclusivo de árbitros o estudios centrados en lesiones/cabeceos sin rendimiento táctico; incluir carga interna/gaze solo si se vincula a desempeño en partido.
4. **Datasets multideporte (`n = 9`, 16.1%):** incluir en `FT-b-dataset` solo si el conjunto reporta clases o métricas separables para deportes colectivos de cancha o fútbol.
5. **Revisiones, notación y metadatos faltantes (`n = 7`, 12.5%):** recuperar el resumen faltante de SPORTDiscus (`PF3-02991`) y confirmar si los estudios notacionales de otros deportes proponen un modelo/instrumento transferible.

---

## 1. Regla de Cegamiento y Flujo Obligatorio

1. **No compartir ni consultar la copia de la otra revisora** hasta terminar el bloque correspondiente.
2. **Paso 1 — Plan Piloto (`Pilot`, 100 registros compartidos):**
   - Ambas revisoras evalúan de forma independiente exactamente los mismos 100 registros (`PF3-00015`, etc., de los cuales 32 corresponden a futsal y 68 a otros deportes).
   - **DETENERSE al llegar a 100/100.** No iniciar la pestaña `Screening` antes de celebrar la reunión de calibración del piloto.
3. **Paso 2 — Evaluación cuantitativa de concordancia ($\kappa$):**
   - Ejecutar:
     ```bash
     python scripts/evaluate_pilot_agreement.py
     ```
   - El script calcula automáticamente el porcentaje de acuerdo, el índice **$\kappa$ de Cohen** (3 clases y elegibilidad binaria), **PABAK** y la concordancia de rutas, además de generar `data/outputs/pilot_reconciliation_report.xlsx` con todas las discrepancias lado a lado.
   - **Criterio de paso del protocolo (§2.5):** si $\kappa \ge 0.60$, se aclaran las diferencias menores y se pasa a `Screening`. Si $\kappa < 0.60$, se refina la redacción de los criterios y se repite el piloto sobre una nueva muestra aleatoria de 100 registros.
4. **Paso 3 — Tamizaje completo (`Screening`, 1,935 registros por revisora):**
   - Incluye **845 registros de futsal (Bloque A)** que aparecen de forma oculta en ambas copias (tamizaje doble independiente) + **1,090 registros de otros deportes** asignados aleatoriamente (`seed = 20261125`) a cada revisora.
   - Tratar las 1,935 filas con exactamente el mismo rigor.
   - Al concluir, ejecutar:
     ```bash
     python scripts/consolidate_screening_prisma.py
     ```
     para consolidar las 3,125 decisiones, listar los conflictos en los 845 registros de futsal para consenso (o arbitraje de una tercera persona revisora) y calcular automáticamente todos los conteos del **Diagrama PRISMA 2020 (Figura 1)** y la matriz definitiva para el **SNAM Nivel 2 (post-inclusión)**.

---

## 2. Vocabulario Controlado de las Hojas Excel

### Columna `Decision`
- `Include`: cumple los criterios de la Tabla 1 del protocolo.
- `Exclude`: no cumple los criterios (obligatorio seleccionar `Reason`).
- `Maybe`: duda razonable (obligatorio asignar ruta tentativa y explicar en `Note`).

### Columna `Route (if included)` — Obligatoria si `Decision` = `Include` o `Maybe`
| Código | Significado operativo |
| :--- | :--- |
| `FT-futsal` | Estudio con datos de futsal (*indoor soccer*, *futebol de salão*, *fútbol sala* cuentan como futsal). **Extracción de texto completo.** |
| `FT-a-review` | Otro deporte: revisión, *survey* o metaanálisis de visión por computador, *tracking*, detección de eventos o modelos xG / valor de acción. **Texto completo.** |
| `FT-b-dataset` | Otro deporte: introduce o evalúa un *dataset* de video, *tracking* o eventos de deportes de equipo. **Texto completo.** |
| `FT-c-xG` | Otro deporte: desarrolla o valida un modelo xG, xA, xT o de valor de acción. **Texto completo.** |
| `FT-d-indoor-CV` | Otro deporte: visión por computador o *tracking* sobre video de partidos de deporte de cancha cubierta (baloncesto, balonmano, voleibol). **Texto completo.** |
| `ABS-other` | Cualquier otro estudio elegible de otro deporte (no cumple a–d). **Extracción solo desde título y resumen.** |

### Columna `Reason (if excluded)` — Obligatoria si `Decision` = `Exclude`
| Motivo | Criterio |
| :--- | :--- |
| `Not a team sport` | Sin deporte, deportes individuales, rugby/otros códigos de fútbol, fútbol de robots, esports. |
| `No performance-analysis method` | Solo pruebas físicas/fisiológicas, antropometría, lesiones, nutrición, psicología o docencia, sin datos de rendimiento en partido o entrenamiento. |
| `Not transferable` | Solo otros deportes: estadística descriptiva manual de partidos sin modelo ni instrumento nuevo transferible. |
| `Wrong study type` | Editoriales, resúmenes de congresos, preprints, tesis o capítulos de libro. |
| `Wrong language` | Texto completo solo disponible en un idioma distinto de inglés, español o portugués. |
| `Retracted` | Publicación retractada (si se detecta alguna adicional durante el tamizaje). |

### Columna `Note`
- Usar para observaciones de desempate o vinculación de reportes múltiples del mismo estudio (por ejemplo: `linked: PF3-01234`).
