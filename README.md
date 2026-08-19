# Avistamientos OVNI: ¿fenómeno físico o fenómeno social?

Proyecto de investigación de la asignatura **Investigación e Innovación** de la
**Maestría en Analítica de Datos** del **Politécnico Grancolombiano**.

**Autores:** Alejandro Quintero y Pablo Stevens Casilimas

---

## 📌 Descripción

Este proyecto analiza el dataset **"UFO Sightings"** de Kaggle (~100.000
avistamientos reportados entre 1906 y 2014, recopilados por la red NUFORC) para
responder una pregunta de investigación doble:

> **¿Qué factores — físicos, geográficos y psicosociales — explican la duración
> y la frecuencia de los avistamientos de objetos voladores no identificados
> (OVNI) reportados en los Estados Unidos entre 1906 y 2014?**

El interés **no** es validar la existencia física de los OVNIs, sino modelar el
**fenómeno observacional y social del reporte**: un objeto de estudio legítimo y
cuantificable para la analítica de datos.

## 🎯 Objetivo

Caracterizar la distribución espacio-temporal de los ~100.000 avistamientos
(¿dónde, cuándo, con qué forma y duración se reportan?) y determinar qué
variables tienen poder explicativo real sobre la **duración reportada** del
avistamiento.

## 🧪 Hipótesis (sustentadas en la literatura)

| # | Hipótesis | Prueba |
|---|---|---|
| **H1** | La forma reportada explica diferencias sistemáticas en la duración percibida | ANOVA / Kruskal-Wallis + regresión |
| **H2** | Existe estacionalidad y dependencia del calendario en los avistamientos | Descomposición estacional (STL) |
| **H3** | La geografía del avistamiento refleja sesgo de reporte, no un patrón físico | Correlación reportes vs. población por estado |
| **H4** | La demora en el reporte distorsiona la duración percibida (memoria reconstructiva) | Correlación + regresión duración ~ demora |

El sistema "avistamiento → reporte" se aborda como un **sistema complejo
adaptativo** (emergencia, retroalimentación mediática y no linealidad), lo que
exige un enfoque metodológico jerárquico (multinivel) y de series temporales.

## 🗂️ Estructura del repositorio

```
├── formulacion_problema.md     # Pregunta, variables, hipótesis, metodología y referencias
├── diagrama_problema.html      # Diagrama visual del problema (abrir en navegador)
├── data_check.py               # Script de EDA: estructura, nulos y outliers del dataset
├── guion_video_nanoban.md      # Guion escena por escena para el video (≤ 4 min)
├── configuracion_remotion.md   # Configuración de Remotion para generar el video
├── U1_Lectura_Fundamental.pdf  # Lectura fundamental del curso
└── README.md                   # Este archivo
```

## 🚀 Cómo empezar

1. **Instalar dependencias** (Python 3.x):

   ```bash
   pip install kagglehub pandas
   ```

2. **Ejecutar el análisis exploratorio de datos**:

   ```bash
   python data_check.py
   ```

   Este script descarga el dataset desde Kaggle y muestra su estructura, tipos,
   valores nulos, valores únicos de `shape` y `country`, estadísticos de la
   duración y el rango de fechas.

3. **Ver el diagrama del problema**: abrir `diagrama_problema.html` en un
   navegador (imprimir a PDF para la entrega).

## 📊 Dataset

- **Fuente:** Kaggle — `rishidamarla/ufo-sightings-approx-100000`
- **Origen original:** NUFORC (National UFO Reporting Center)
- **Registros:** ~100.000 avistamientos
- **Periodo:** 1906–2014
- **Variables clave:** fecha/hora (`datetime`), ciudad, estado, país, forma
  reportada (`shape`), duración reportada en segundos (`duration (seconds)`) y
  comentarios del testigo.

### Variable dependiente

| Variable | Tipo | Justificación |
|---|---|---|
| `duration (seconds)` | Continua (regresión) | Resultado cuantitativo central del evento; modelable con regresión lineal/log-lineal. |

### Variables independientes

`shape` (forma reportada), `datetime` (→ temporada, mes, día de la semana, hora),
coordenadas/estado (proxy de densidad poblacional), demora entre avistamiento y
reporte, densidad poblacional por estado (merge externo con censo de EE. UU.) y
cobertura mediática (proxy).

## 🎬 Video

El repositorio incluye el guion para un video de **≤ 4 minutos**
(`guion_video_nanoban.md`) que comunica el problema de investigación de forma
divulgativa. Las imágenes se generan con **Nano Banana** (Google AI Studio) y la
edición se realiza con **CapCut / Clipchamp** (gratuitas). Para una generación
programática del video, el proyecto incluye la configuración de **Remotion**
(`configuracion_remotion.md`).

## 📚 Referencias principales

- Bird, T. J., et al. (2014). *Statistical solutions for error and bias in global citizen science datasets.*
- Farrell, G., & Pease, K. (2007). *The sting in the tail: seasonal crime patterns.*
- Hynek, J. A. (1972). *The UFO Experience: A Scientific Inquiry.*
- Kasperson, R. E., et al. (1988). *The social amplification of risk: A conceptual framework.*
- Loftus, E. F. (2005). *Planting misinformation in the human mind: A 30-year investigation of the malleability of memory.*
- Sturrock, P. A. (1999). *The UFO Enigma: A New Review of the Physical Evidence.*
- Westrum, R. (1977). *Social intelligence about anomalies: The case of UFOs.*

---

**Politécnico Grancolombiano · Maestría en Analítica de Datos · Investigación e Innovación**
