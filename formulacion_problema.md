# Formulación del Problema de Investigación

**Curso:** Investigación e Innovación — Maestría en Analítica de Datos
**Institución:** Politécnico Grancolombiano
**Dataset:** *UFO Sightings (~100,000 registros)* — Kaggle: `rishidamarla/ufo-sightings-approx-100000` (fuente original: NUFORC, 1906–2014)

---

## 1. Pregunta / Problema de investigación

> **¿Qué factores — físicos, geográficos y psicosociales — explican la duración y la frecuencia de los avistamientos de objetos voladores no identificados (OVNI) reportados en los Estados Unidos entre 1906 y 2014?**

El problema es doble:
1. **Descriptivo**: caracterizar la distribución espacio-temporal de los ~100.000 avistamientos (¿dónde, cuándo, con qué forma y duración se reportan?).
2. **Explicativo**: determinar qué variables (forma reportada, estacionalidad, densidad poblacional, demora en el reporte) tienen poder explicativo real sobre la **duración reportada** del avistamiento — nuestra variable dependiente.

El interés no es validar la existencia física de OVNIs, sino modelar el **fenómeno observacional y social del reporte**, un objeto de estudio legítimo y cuantificable para la analítica de datos.

---

## 2. Variables

### Variable dependiente (a explicar)
| Variable | Tipo | Justificación |
|---|---|---|
| `duration (seconds)` — duración reportada del avistamiento | Continua (regresión) | Es el resultado cuantitativo central del evento; captura la percepción del testigo y es modelable con regresión lineal/log-lineal. |

### Variables independientes (explicativas)
| Variable | Derivación | Rol esperado |
|---|---|---|
| `shape` — forma reportada | Directa | Predictora principal de la duración percibida |
| `datetime` | → temporada, mes, día de la semana, hora | Estacionalidad y disponibilidad del testigo |
| `latitude`, `longitude`, `state`, `country` | Directa | Geografía; proxy de densidad poblacional |
| `date posted` − `datetime` | Derivada (días de demora) | Efecto de memoria reconstructiva |
| Densidad poblacional (por estado) | Merge externo con censo de EE.UU. | Sesgo de reporte |
| Cobertura mediática (reportes/semana) | Derivada (proxy) | Retroalimentación mediática |

---

## 3. Hipótesis (máximo 4) sustentadas en la literatura

### H1 — La forma reportada explica diferencias sistemáticas en la duración percibida
**Planteamiento:** Los avistamientos reportados como "luces" o "esferas" tienen duraciones percibidas menores que los reportados como "triángulos", "discos" o "objetos grandes".
**Sustento:** Hynek (1972) clasificó los encuentros cercanos y documentó que la duración percibida varía según el tipo de fenómeno reportado; Sturrock (1999) compiló distribuciones de duración distintas según la clase de objeto. La percepción de un objeto cercano con estructura (triángulo/disco) genera estimaciones de duración mayores que una luz lejana y pasiva.
**Prueba:** ANOVA / Kruskal-Wallis sobre `duration (seconds)` por `shape` + regresión con `shape` como predictora.

### H2 — Existe estacionalidad y dependencia del calendario en los avistamientos
**Planteamiento:** La frecuencia de reportes es significativamente mayor en verano (julio–agosto), los fines de semana y las horas nocturnas.
**Sustento:** La literatura sobre "testigo disponible" (Sturrock, 1999) y la estacionalidad de la actividad humana al aire libre (Farrell & Pease, 2007, en criminología) muestran que los fenómenos de reporte dependen de cuántas personas están fuera de sus casas en condiciones de observar. Análisis previos de este mismo dataset confirman picos en julio-agosto y madrugada.
**Prueba:** Series temporales mensuales/semanales + test de estacionalidad (descomposición STL, test de Kruskal-Wallis por mes y día de semana).

### H3 — La geografía del avistamiento refleja sesgo de reporte, no un patrón físico
**Planteamiento:** La concentración geográfica de los avistamientos se explica principalmente por la densidad poblacional de cada estado; a mayor población, mayor número de reportes.
**Sustento:** Westrum (1977) demostró que la difusión de reportes OVNI es socialmente desigual; en ciencia ciudadana, Bird et al. (2014) documentaron que el sesgo de reporte (mayor densidad de observadores → más reportes) domina los patrones espaciales aparentes.
**Prueba:** Correlación reportes/estado vs. población/estado; tasa de reportes por 100.000 habitantes y comparación de residuos tras controlar población.

### H4 — La demora en el reporte distorsiona la duración percibida (memoria reconstructiva)
**Planteamiento:** A mayor número de días entre el avistamiento y el reporte (`date posted` − `datetime`), mayor y más variable es la duración reportada.
**Sustento:** Loftus (2005) y la literatura sobre memoria episódica muestran que el recuerdo de eventos breves se reconstruye y distorsiona con el tiempo; estudios de testigos oculares (estimación de duración de eventos) encuentran sobreestimación progresiva con la demora.
**Prueba:** Correlación + regresión de `duration (seconds)` sobre días de demora, controlando por `shape` y temporada.

---

## 4. Diagrama del problema y enfoque de complejidad

**Ver archivo `diagrama_problema.html`** (abrir en navegador; imprimir a PDF para entrega).

### Elementos propios del problema (dentro del sistema analizable)
- Duración reportada (VD)
- Forma reportada (VI)
- Fecha/hora del avistamiento (VI)
- Ubicación geográfica (VI)
- Demora en el reporte (VI)
- Comentario del testigo (texto no estructurado)

### Elementos contextuales (fuera del dataset, modulan el problema)
- Densidad poblacional y urbanización
- Clima y condiciones de visibilidad
- Cobertura mediática y cultura popular (cine, series)
- Eventos astronómicos (meteoros, Venus, satélites)
- Marco histórico (Guerra Fría, era de internet)
- Disponibilidad de testigos al aire libre

### ¿Rasgos de complejidad? **Sí — enfoque de complejidad requerido.**
El sistema "avistamiento → reporte" es un **sistema complejo adaptativo** porque:
1. **Emergencia**: los patrones agregados (olas de avistamientos, clústeres) emergen de decisiones individuales de reportar, sin coordinación central.
2. **Retroalimentación**: la cobertura mediática amplifica los reportes, que a su vez generan más cobertura (amplificación social del riesgo/atención — Kasperson et al., 1988).
3. **No linealidad**: un evento trivial (un meteoro) puede desencadenar una ola masiva de reportes en cadena.
4. **Agentes heterogéneos**: testigos con distinta percepción, cultura y motivación para reportar.
5. **Autoorganización**: las "oleadas" de reportes se forman sin ningún coordinador.

**Implicación metodológica**: no es válido modelar la duración solo con variables "físicas"; los modelos deben incluir confusores sociales (población, calendario, medios) y considerar efectos de interacción y retroalimentación. Se sugiere un enfoque jerárquico (multinivel: reporte → condado → estado → año) y análisis de series temporales con detección de olas.

---

## 5. Metodología prevista (resumen)

1. **EDA** con `data_check.py` (estructura, nulos, outliers de duración).
2. **Limpieza**: corregir tipos de `datetime`, eliminar duraciones imposibles, imputar/eliminar coordenadas nulas.
3. **Pruebas de hipótesis**: ANOVA/Kruskal-Wallis (H1), descomposición estacional (H2), correlación población-reportes (H3), regresión duración~demora (H4).
4. **Modelo integrador**: regresión log-lineal multinivel con `duration (seconds)` como VD y los factores de H1–H4 como predictores.
5. **Validación**: validación cruzada + análisis de residuos + chequeo de la hipótesis nula con datos simulados.

---

## Referencias

- Bird, T. J., et al. (2014). *Statistical solutions for error and bias in global citizen science datasets.* Biological Conservation.
- Farrell, G., & Pease, K. (2007). *The sting in the tail: seasonal crime patterns.* In: Imagination for Crime Prevention.
- Hynek, J. A. (1972). *The UFO Experience: A Scientific Inquiry.* Henry Regnery.
- Kahneman, D., & Tversky, A. (1973). *On the psychology of prediction.* Psychological Review.
- Kasperson, R. E., et al. (1988). *The social amplification of risk: A conceptual framework.* Risk Analysis.
- Loftus, E. F. (2005). *Planting misinformation in the human mind: A 30-year investigation of the malleability of memory.* Learning & Memory.
- Sturrock, P. A. (1999). *The UFO Enigma: A New Review of the Physical Evidence.* Warner Books.
- Westrum, R. (1977). *Social intelligence about anomalies: The case of UFOs.* Social Studies of Science.