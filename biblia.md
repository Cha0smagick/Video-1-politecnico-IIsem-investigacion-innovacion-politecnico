# BIBLIA DEL PROYECTO — AVISTAMIENTOS OVNI (VIDEO · CORTE II)

> Regla global del proyecto. Todo trabajo sobre este repositorio (investigación,
> scripts, video) DEBE seguir EXACTAMENTE lo documentado aquí. No improvisar.

---

## 0. Propósito

Proyecto de investigación de la asignatura **Investigación e Innovación** de la
**Maestría en Analítica de Datos** del **Politécnico Grancolombiano**, con su
**video divulgativo** como entregable. Analiza el dataset *UFO Sightings*
(Kaggle `rishidamarla/ufo-sightings-approx-100000`, origen NUFORC, ~100.000
avistamientos, 1906–2014) para modelar el **fenómeno observacional y social del
reporte** — no la existencia física de los OVNIs.

**Autores:** Alejandro Quintero Ruiz · Pablo Stevens Casilimas

**Pregunta de investigación:**
> ¿Qué factores — físicos, geográficos y psicosociales — explican la duración y
> la frecuencia de los avistamientos OVNI reportados en los EE. UU. entre 1906
> y 2014?

**Hipótesis (4, sustentadas en literatura):**
| # | Hipótesis | Prueba |
|---|---|---|
| H1 | La forma reportada explica diferencias en la duración percibida | ANOVA/Kruskal-Wallis + regresión |
| H2 | Estacionalidad y dependencia del calendario (verano, fines de semana, noche) | STL + Kruskal-Wallis por mes/día |
| H3 | La geografía refleja sesgo de reporte (población → reportes) | Correlación reportes vs. población por estado |
| H4 | La demora en el reporte distorsiona la duración recordada (memoria reconstructiva) | Correlación + regresión duración ~ demora |

**Enfoque:** sistema complejo adaptativo (emergencia, retroalimentación
mediática, no linealidad) → modelo integrador **multinivel** (reporte → condado
→ estado → año) con series temporales y detección de olas.

---

## 1. Pipeline obligatorio del video (5 pasos)

> ⚠️ Este proyecto usa el pipeline **PIL + edge-tts + ffmpeg** (scripts Python),
> NO el pipeline Remotion de la biblia global de videos
> (`video-standards.md`). Las únicas referencias Remotion aquí son el
> `configuracion_remotion.md` (setup opcional de la skill `generate-video`) y
> el `guion_video_nanoban.md` (prompts para generador de imágenes).

### Paso 1 — Guion
- Archivo: `guion_video_nanoban.md` — 12 escenas (e1..e12).
- Por escena: prompt de imagen IA, narración (texto exacto del locutor) y texto en pantalla (subtítulo).
- Duración objetivo total: **≤ 4:00** (240 s). Control de tiempo por bloques: introducción 1–4 = 72 s · hipótesis 5–8 = 80 s · diagrama+complejidad 9–10 = 50 s · metodología+cierre 11–12 = 38 s.

### Paso 2 — Imágenes (dos vías alternativas)
1. **Nano Banana Pro vía Puter.js** (preferida): `generador-imagenes/generar_imagenes.mjs`
   - Modelo: `google/gemini-3-pro-image-preview` (Nano Banana Pro).
   - **Sin API keys**: usa `PUTER_AUTH_TOKEN` si está definido; si no, abre navegador y hace login en puter.com.
   - Resolución: ratio `{w: 1920, h: 1080}`. Salida: `out/assets/generated/<id>.png`.
   - Flags: `--test` (muestras, NO consume créditos) · `--solo=N` (1-based) · idempotente (salta archivos existentes).
   - **Regla de prompts: prohibido texto/letras/palabras en la imagen** (los títulos van después). Base de estilo repetida al inicio de CADA prompt (ver §4).
2. **Fallback programático PIL**: `build/gen_images.py`
   - Genera las 12 PNG 1920x1080 vectoriales en `build/img/escenaN.png` con `PIL` (usa Arial de `C:\Windows\Fonts`).
   - Ejecutar: `python build/gen_images.py` → imprime "12 imagenes generadas".

### Paso 3 — Narración (edge-tts)
- Script: `build/gen_video.py` (integrado en el paso 4).
- Voz: **`es-CO-SalomeNeural`** (NOTA: la biblia global usa `GonzaloNeural` masculina; este proyecto usa SalomeNeural femenina).
- Ejecutable edge-tts: `C:\Users\USER\AppData\Local\Programs\Python\Python312\Scripts\edge-tts.exe`.
- 1 MP3 por escena: `build/audio/escenaN.mp3`. Textos verbatim en el dict `NARR` del script.

### Paso 4 — Ensamblaje (ffmpeg)
- Script: `build/gen_video.py`.
- `TARGET` (s) por escena: `[12, 18, 18, 22, 20, 18, 20, 20, 24, 22, 20, 16]` (suma = 230 s).
- Duración por escena = `max(TARGET[i], audio_dur(i) + 0.5)`.
- Por escena: `ffmpeg -loop 1 -i img -i mp3 -vf scale=1920:1080 -af apad=whole_dur -t sd -r 30 -c:v libx264 -tune stillimage -pix_fmt yuv420p -c:a aac -b:a 192k -shortest` → `build/scenes/escenaN.mp4`.
- Concat con `build/scenes/lista.txt` (`-f concat -safe 0 -c copy`) → **`Avistamientos_OVNI_video_final.mp4`**.
- **Aborta (exit 1) si el total supera 240 s.**

### Paso 5 — Verificación y entrega
- Verificar con `ffprobe`: duración final debe estar en **210–240 s** (rango objetivo del script).
- Entregables: video final `.mp4` + `diagrama_problema.html` (imprimir a PDF para la entrega).

---

## 2. Estructura del repositorio

```
Video - corte II/
├── README.md                        # Portada del proyecto: pregunta, hipótesis, dataset, referencias
├── formulacion_problema.md          # Pregunta, variables, hipótesis, complejidad y metodología
├── diagrama_problema.html           # Diagrama visual del problema (abrir en navegador → PDF)
├── data_check.py                    # EDA: kagglehub + pandas (estructura, nulos, shape, country, duración)
├── guion_video_nanoban.md           # Guion escena por escena para el video (≤ 4 min)
├── configuracion_remotion.md        # Setup opcional de Remotion para la skill generate-video
├── biblia.md                        # Este archivo
├── U1_Lectura_Fundamental.pdf       # Lectura fundamental del curso
├── Avistamientos_OVNI_video_final.mp4   # Video final entregado
├── build/
│   ├── gen_images.py                # Genera 12 PNG 1920x1080 vectoriales (PIL) en build/img/
│   ├── gen_video.py                 # Pipeline edge-tts → escenas mp4 → concat → verificación
│   ├── audio/escena1..12.mp3 (+ _test.mp3)   # Narración por escena
│   ├── img/escena1..12.png          # Imágenes generadas por gen_images.py
│   └── scenes/escena1..12.mp4 + lista.txt    # Escenas ensambladas y lista de concat
└── generador-imagenes/
    ├── generar_imagenes.mjs         # Generador Nano Banana Pro vía Puter.js (sin API keys)
    └── package.json                 # Dependencia: @heyputer/puter.js ^2.6.1
```

---

## 3. Dataset y variables

- **Fuente:** Kaggle `rishidamarla/ufo-sightings-approx-100000` → `ufo_sighting_data.csv` (vía `kagglehub`).
- **Origen:** NUFORC · ~100.000 registros · 1906–2014.
- **VD:** `duration (seconds)` — continua, regresión lineal/log-lineal.
- **VI:** `shape` (forma), `datetime` (→ temporada, mes, día de semana, hora), `latitude/longitude/state/country`, demora (`date posted` − `datetime`), densidad poblacional por estado (merge censo EE. UU.), cobertura mediática (proxy reportes/semana).

---

## 4. Estándares visuales

- **Base de estilo IA (repetir al inicio de CADA prompt):**
  `Flat modern vector illustration, deep navy background (#0B1026), warm amber and cyan accents, clean geometric composition, minimalist, high contrast, 16:9 widescreen, no text, no letters, no words.`
- **Paleta PIL** (`build/gen_images.py`): navy `#0B1026` · panel `#121A3A` · ámbar `#F59E0B` · cian `#06B6D4` · blanco `#F0F4FF` · gris `#8C96B4`.
- **Paleta guion/HTML** (variante): ámbar `#FFB84C` · cian `#4DD0E1` · panel `#141B3A`/`#1B2450`.
- **Fuente (PIL):** Arial (`arialbd.ttf`/`arial.ttf`/`ariali.ttf` de `C:\Windows\Fonts`).
- Elementos comunes por escena: estrellas de fondo, barra ámbar+cian superior (12+6 px) e inferior, paneles redondeados `NAVY2`, insignia institucional "PG · Politécnico Grancolombiano".
- **Nunca texto dentro de las imágenes IA** (solo en las PIL o en postproducción).

---

## 5. Estándares de audio y video

- Narración: edge-tts, voz `es-CO-SalomeNeural`, ritmo ~150 palabras/minuto.
- Video: 1920x1080, 30 fps, H.264 (`libx264 -tune stillimage -pix_fmt yuv420p`), AAC 192 kbps.
- Sin BGM en este pipeline (no hay `bgm.mp3`; la biblia global sí lo exige — este proyecto no lo usa).
- Duración final objetivo del script: 210–240 s.

---

## 6. Errores conocidos (no repetir)

- **El MP4 final entregado NO coincide con el spec del script:** `Avistamientos_OVNI_video_final.mp4` es **720x1280 (vertical 9:16) y dura 296.32 s (4:56)**, mientras que `gen_video.py` produce 1920x1080 horizontal ≤ 240 s. El artefacto fue renderizado por otro proceso (probablemente Remotion/variante TikTok). Si se regenera con el script, el resultado será horizontal y más corto.
- `gen_video.py` **aborta (exit 1) si total > 240 s**: ajustar `TARGET` o acortar narraciones antes de ejecutar.
- **PowerShell: no usar `&&`** → separar comandos con `;` (biblia global y `configuracion_remotion.md`).
- Imágenes IA pueden salir con texto basura → pedir "no text" de nuevo o regenerar (`--solo=N` para regenerar una sola).
- `edge-tts` debe invocarse con la ruta completa del exe (no basta `edge-tts` en PATH).
- Puter.js: sin `PUTER_AUTH_TOKEN` abre navegador (entorno no interactivo → definir el token o hacer login una vez).
- Remotion (solo si se usa la skill `generate-video`): el proyecto Remotion debe existir y ser funcional; `GOOGLE_AI_API_KEY` opcional (si falta, la skill omite imágenes IA). Node 18+.

---

## 7. Referencias clave

- Bird, T. J., et al. (2014). *Statistical solutions for error and bias in global citizen science datasets.*
- Farrell, G., & Pease, K. (2007). *The sting in the tail: seasonal crime patterns.*
- Hynek, J. A. (1972). *The UFO Experience: A Scientific Inquiry.*
- Kahneman, D., & Tversky, A. (1973). *On the psychology of prediction.*
- Kasperson, R. E., et al. (1988). *The social amplification of risk.*
- Loftus, E. F. (2005). *Planting misinformation in the human mind.*
- Sturrock, P. A. (1999). *The UFO Enigma.*
- Westrum, R. (1977). *Social intelligence about anomalies: The case of UFOs.*

---

**Politécnico Grancolombiano · Maestría en Analítica de Datos · Investigación e Innovación · Video corte II**