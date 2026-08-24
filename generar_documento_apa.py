# -*- coding: utf-8 -*-
"""
Genera el documento final (normas APA 7.a ed.) de la fase de investigacion
'Avistamientos OVNI: ?fenomeno fisico o fenomeno social?'.
Politecnico Grancolombiano - Maestria en Analitica de Datos - Investigacion e Innovacion.
Autores: Alejandro Quintero Ruiz y Pablo Stevens Casilimas.
"""
import os
from reportlab.lib.pagesizes import letter
from reportlab.lib.units import inch
from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER, TA_JUSTIFY, TA_LEFT
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfbase.pdfmetrics import registerFontFamily
from reportlab.platypus import (SimpleDocTemplate, Paragraph, Spacer, PageBreak,
                                Table, TableStyle)
from reportlab.lib.styles import ParagraphStyle

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                   "Documento_Final_Investigacion_OVNI_APA.pdf")

# ----------------------------------------------------------------------------
# Fuentes: Times New Roman (fallback a Times-Roman integrado)
# ----------------------------------------------------------------------------
FONTS_DIR = "C:/Windows/Fonts"
_fonts = {
    "Times-Roman": ("times.ttf", "Times-Roman"),
    "Times-Bold": ("timesbd.ttf", "Times-Bold"),
    "Times-Italic": ("timesi.ttf", "Times-Italic"),
    "Times-BoldItalic": ("timesbi.ttf", "Times-BoldItalic"),
}
for _name, (_file, _fallback) in _fonts.items():
    _path = os.path.join(FONTS_DIR, _file)
    if os.path.exists(_path):
        pdfmetrics.registerFont(TTFont(_name, _path))
    else:
        pdfmetrics.registerFont(TTFont(_name, _fallback))

registerFontFamily("Times-Roman", normal="Times-Roman", bold="Times-Bold",
                   italic="Times-Italic", boldItalic="Times-BoldItalic")

# ----------------------------------------------------------------------------
# Estilos APA 7
# ----------------------------------------------------------------------------
S = {}
S["normal"] = ParagraphStyle("normal", fontName="Times-Roman", fontSize=12,
                             leading=24, alignment=TA_JUSTIFY,
                             firstLineIndent=0.5 * inch, spaceAfter=0)
S["noindent"] = ParagraphStyle("noindent", parent=S["normal"], firstLineIndent=0)
S["title_pg2"] = ParagraphStyle("title_pg2", parent=S["normal"],
                                alignment=TA_CENTER, firstLineIndent=0,
                                fontName="Times-Bold", spaceAfter=18)
S["h1"] = ParagraphStyle("h1", parent=S["normal"], fontName="Times-Bold",
                         alignment=TA_CENTER, firstLineIndent=0, spaceBefore=18,
                         spaceAfter=6)
S["h2"] = ParagraphStyle("h2", parent=S["normal"], fontName="Times-Bold",
                         alignment=TA_LEFT, firstLineIndent=0, spaceBefore=12,
                         spaceAfter=4)
S["h3"] = ParagraphStyle("h3", parent=S["normal"], fontName="Times-BoldItalic",
                         alignment=TA_LEFT, firstLineIndent=0, spaceBefore=10,
                         spaceAfter=2)
S["ecuacion"] = ParagraphStyle("ecuacion", parent=S["normal"],
                               alignment=TA_CENTER, firstLineIndent=0,
                               spaceBefore=6, spaceAfter=6)
S["ref"] = ParagraphStyle("ref", parent=S["normal"], leftIndent=0.5 * inch,
                          firstLineIndent=-0.5 * inch)
S["tabla_nota"] = ParagraphStyle("tabla_nota", fontName="Times-Roman", fontSize=10,
                                 leading=13, alignment=TA_JUSTIFY, spaceBefore=2,
                                 spaceAfter=10)
S["tabla_celda"] = ParagraphStyle("tabla_celda", fontName="Times-Roman", fontSize=10,
                                  leading=12, alignment=TA_LEFT)
S["tabla_celda_c"] = ParagraphStyle("tabla_celda_c", parent=S["tabla_celda"],
                                    alignment=TA_CENTER)
S["tabla_head"] = ParagraphStyle("tabla_head", parent=S["tabla_celda"],
                                 fontName="Times-Bold", alignment=TA_CENTER)
S["portada_titulo"] = ParagraphStyle("portada_titulo", fontName="Times-Bold",
                                     fontSize=12, leading=24, alignment=TA_CENTER)
S["portada_linea"] = ParagraphStyle("portada_linea", parent=S["noindent"],
                                    alignment=TA_CENTER)
S["portada_afiliacion"] = ParagraphStyle("portada_afiliacion", parent=S["portada_linea"])


def _pagina(canvas, doc):
    canvas.saveState()
    canvas.setFont("Times-Roman", 12)
    canvas.drawRightString(letter[0] - 1 * inch, letter[1] - 0.75 * inch,
                           str(doc.page))
    canvas.restoreState()


def _tabla(datos, anchos, alineacion="L"):
    """datos: lista de listas de celdas (str o Paragraph)."""
    body = []
    for i, fila in enumerate(datos):
        celdas = []
        for j, celda in enumerate(fila):
            if isinstance(celda, Paragraph):
                celdas.append(celda)
            else:
                if i == 0:
                    celdas.append(Paragraph(celda, S["tabla_head"]))
                else:
                    st = S["tabla_celda"] if alineacion == "L" else S["tabla_celda_c"]
                    celdas.append(Paragraph(celda, st))
        body.append(celdas)
    t = Table(body, colWidths=anchos, repeatRows=1)
    t.setStyle(TableStyle([
        ("GRID", (0, 0), (-1, -1), 0.5, colors.black),
        ("BACKGROUND", (0, 0), (-1, 0), colors.Color(0.92, 0.92, 0.92)),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("LEFTPADDING", (0, 0), (-1, -1), 5),
        ("RIGHTPADDING", (0, 0), (-1, -1), 5),
        ("TOPPADDING", (0, 0), (-1, -1), 4),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 4),
    ]))
    return t


def main():
    doc = SimpleDocTemplate(OUT, pagesize=letter,
                            leftMargin=1 * inch, rightMargin=1 * inch,
                            topMargin=1 * inch, bottomMargin=1 * inch,
                            title="Avistamientos OVNI: ?fenomeno fisico o fenomeno social?",
                            author="Alejandro Quintero Ruiz; Pablo Stevens Casilimas")
    story = []

    # ============================ PORTADA ============================
    story.append(Spacer(1, 1.6 * inch))
    story.append(Paragraph(
        "Avistamientos de Objetos Voladores No Identificados en Estados Unidos "
        "(1906–2014): Factores físicos, geográficos y psicosociales que explican "
        "la duración y la frecuencia de los reportes", S["portada_titulo"]))
    story.append(Spacer(1, 0.8 * inch))
    story.append(Paragraph("Alejandro Quintero Ruiz", S["portada_linea"]))
    story.append(Paragraph("Pablo Stevens Casilimas", S["portada_linea"]))
    story.append(Spacer(1, 0.6 * inch))
    story.append(Paragraph("Politécnico Grancolombiano", S["portada_afiliacion"]))
    story.append(Paragraph("Maestría en Analítica de Datos", S["portada_afiliacion"]))
    story.append(Paragraph("Investigación e Innovación", S["portada_afiliacion"]))
    story.append(Spacer(1, 0.6 * inch))
    story.append(Paragraph("22 de agosto de 2026", S["portada_linea"]))
    story.append(PageBreak())

    # ============================ RESUMEN ============================
    story.append(Paragraph("Resumen", S["h1"]))
    story.append(Paragraph(
        "Los avistamientos de objetos voladores no identificados (OVNI) constituyen "
        "un fenómeno observacional y social cuantificable: el interés no es validar "
        "la existencia física de tales objetos, sino modelar el proceso del reporte. "
        "Este proyecto analiza el conjunto de datos <i>UFO Sightings</i> (~100.000 "
        "registros de la red NUFORC, 1906–2014, publicados en Kaggle) para responder "
        "qué factores físicos, geográficos y psicosociales explican la duración y la "
        "frecuencia de los avistamientos reportados en Estados Unidos. Se formulan "
        "cuatro hipótesis sustentadas en la literatura: la forma reportada influye en "
        "la duración percibida; existe estacionalidad y dependencia del calendario; la "
        "geografía refleja un sesgo de reporte asociado a la densidad poblacional; y la "
        "demora en el reporte distorsiona la duración por memoria reconstructiva. El "
        "sistema se aborda como un sistema complejo adaptativo, lo que exige un enfoque "
        "jerárquico multinivel y de series temporales. Se definen dos objetivos "
        "generales y nueve objetivos específicos operativos, un cronograma realista de "
        "diez semanas y un método estadístico supervisado: regresión lineal múltiple y "
        "un modelo log-lineal multinivel de Poisson con efectos aleatorios por estado y "
        "año, complementado con contrastes no paramétricos, descomposición estacional "
        "y validación cruzada.", S["normal"]))
    story.append(Spacer(1, 6))
    story.append(Paragraph(
        "<b>Palabras clave:</b> avistamientos OVNI; sistema complejo adaptativo; "
        "modelo multinivel; ciencia ciudadana; sesgo de reporte", S["noindent"]))

    # ============================ 1. PREGUNTA PROBLEMA ============================
    story.append(PageBreak())
    story.append(Paragraph("1. Pregunta problema", S["h1"]))
    story.append(Paragraph(
        "<b>¿Qué factores —físicos, geográficos y psicosociales— explican la "
        "duración y la frecuencia de los avistamientos de objetos voladores no "
        "identificados (OVNI) reportados en los Estados Unidos entre 1906 y 2014?</b>",
        S["normal"]))
    story.append(Paragraph(
        "El problema es doble. En primer lugar, es <b>descriptivo</b>: caracterizar "
        "la distribución espacio-temporal de los ~100.000 avistamientos (dónde, "
        "cuándo, con qué forma y duración se reportan). En segundo lugar, es "
        "<b>explicativo</b>: determinar qué variables —forma reportada, "
        "estacionalidad, densidad poblacional y demora en el reporte— tienen poder "
        "explicativo real sobre la duración reportada del avistamiento, que "
        "constituye la variable dependiente del estudio.", S["normal"]))
    story.append(Paragraph(
        "El sistema se modela como un <b>sistema complejo adaptativo</b> con cinco "
        "rasgos identificados: emergencia (los patrones agregados, como las olas de "
        "avistamientos, surgen de decisiones individuales de reportar); "
        "retroalimentación (la cobertura mediática amplifica los reportes, que a su "
        "vez generan más cobertura); no linealidad (un evento trivial, como un "
        "meteoro, puede desencadenar una ola masiva de reportes); agentes "
        "heterogéneos (testigos con distinta percepción, cultura y motivación); y "
        "autoorganización (las oleadas se forman sin coordinador central).", S["normal"]))
    story.append(Paragraph(
        "Los elementos propios del problema —dentro del sistema analizable— son la "
        "duración reportada (variable dependiente), la forma reportada, la fecha y "
        "hora, la ubicación geográfica, la demora en el reporte y el comentario del "
        "testigo. Los elementos contextuales —fuera del dataset, pero moduladores— "
        "son la densidad poblacional, el clima y la visibilidad, la cobertura "
        "mediática y la cultura popular, los eventos astronómicos, el marco "
        "histórico y la disponibilidad de testigos. El contexto no es ruido: es "
        "parte del mecanismo generador de los datos.", S["normal"]))

    # ============================ 2. OBJETIVOS ============================
    story.append(PageBreak())
    story.append(Paragraph("2. Objetivos", S["h1"]))

    story.append(Paragraph("2.1. Objetivos generales", S["h2"]))
    story.append(Paragraph(
        "<b>OG1.</b> Caracterizar la distribución espacio-temporal de los "
        "avistamientos OVNI reportados en Estados Unidos entre 1906 y 2014 e "
        "identificar los factores físicos, geográficos y psicosociales que explican "
        "su duración y su frecuencia, desde el enfoque de un sistema complejo "
        "adaptativo.", S["normal"]))
    story.append(Paragraph(
        "<b>OG2.</b> Construir un modelo estadístico jerárquico (multinivel "
        "log-lineal) que integre los predictores derivados de las hipótesis H1 a H4 "
        "para explicar la duración y la frecuencia de los reportes, controlando los "
        "sesgos de reporte de origen poblacional, calendario y mediático.",
        S["normal"]))

    story.append(Paragraph("2.2. Objetivos específicos", S["h2"]))
    story.append(Paragraph(
        "Cada objetivo específico constituye una tarea operativa con un producto "
        "entregable asociado (ver cronograma en la sección 3):", S["normal"]))
    oes = [
        ("OE1", "Descargar el conjunto de datos mediante <i>kagglehub</i> y ejecutar "
                "el análisis exploratorio de datos (estructura, tipos, valores nulos "
                "y valores atípicos de la duración)."),
        ("OE2", "Limpiar y transformar los datos: corregir el tipo de <i>datetime</i>, "
                "eliminar duraciones imposibles e imputar o eliminar coordenadas nulas."),
        ("OE3", "Derivar las variables analíticas: temporada, mes, día de la semana, "
                "hora, días de demora entre el avistamiento y el reporte, y tasa de "
                "reportes por 100.000 habitantes."),
        ("OE4", "Enriquecer el dataset con el merge externo de densidad poblacional "
                "por estado (censo de Estados Unidos) y con un proxy de cobertura "
                "mediática."),
        ("OE5", "Contrastar H1: aplicar ANOVA/Kruskal-Wallis y regresión de la "
                "duración sobre la forma reportada."),
        ("OE6", "Contrastar H2: descomposición estacional (STL) y prueba de "
                "Kruskal-Wallis por mes y día de la semana."),
        ("OE7", "Contrastar H3: correlación entre reportes y población por estado y "
                "análisis de residuos tras controlar la población."),
        ("OE8", "Contrastar H4: regresión de la duración sobre los días de demora, "
                "controlando por forma reportada y temporada."),
        ("OE9", "Ajustar y validar el modelo integrador multinivel log-lineal "
                "(reporte → condado → estado → año) con validación cruzada y análisis "
                "de residuos, y elaborar el documento final en normas APA junto con el "
                "video de sustentación (máximo 5 minutos) que vincule a todos los "
                "integrantes del equipo."),
    ]
    for cod, txt in oes:
        story.append(Paragraph(f"<b>{cod}.</b> {txt}", S["normal"]))

    # ============================ 3. CRONOGRAMA ============================
    story.append(PageBreak())
    story.append(Paragraph("3. Cronograma", S["h1"]))
    story.append(Paragraph(
        "La programación propuesta cubre diez semanas a partir del inicio del "
        "semestre (agosto de 2026). Cada objetivo específico se asocia con semanas "
        "de ejecución y un producto entregable verificable:", S["normal"]))
    story.append(Spacer(1, 6))
    cron = [
        ["Objetivo específico", "Semanas", "Producto entregable"],
        ["OE1. Descarga y EDA inicial", "1",
         "Informe de EDA: estructura, tipos, nulos y valores atípicos"],
        ["OE2. Limpieza y transformación", "2–3",
         "Dataset limpio: datetime corregido, duraciones válidas, coordenadas tratadas"],
        ["OE3. Variables derivadas", "3",
         "Temporada, mes, día, hora, demora en días y tasa por 100.000 hab."],
        ["OE4. Enriquecimiento contextual", "4",
         "Dataset con densidad poblacional por estado y proxy de cobertura mediática"],
        ["OE5. Contraste H1 (forma → duración)", "4–5",
         "Resultados ANOVA/Kruskal-Wallis y regresión, con gráficos"],
        ["OE6. Contraste H2 (estacionalidad)", "5",
         "Descomposición STL y pruebas por mes y día de la semana"],
        ["OE7. Contraste H3 (población → reportes)", "6",
         "Correlación reportes-población y tasas por 100.000 habitantes"],
        ["OE8. Contraste H4 (demora → duración)", "6–7",
         "Regresión duración ~ demora con controles"],
        ["OE9. Modelo multinivel y validación", "7–8",
         "Modelo log-lineal multinivel ajustado, validación cruzada y residuos"],
        ["OE9. Documento final y video", "9–10",
         "Documento en normas APA y video de sustentación (≤ 5 min) publicado"],
    ]
    story.append(_tabla(cron, [2.4 * inch, 0.85 * inch, 3.25 * inch]))
    story.append(Paragraph(
        "<i>Nota.</i> La duración de cada tarea contempla tiempos de revisión, "
        "reprocesamiento de datos y ajuste de resultados entre los dos integrantes "
        "del equipo.", S["tabla_nota"]))

    # ============================ 4. METODOLOGÍA ============================
    story.append(PageBreak())
    story.append(Paragraph("4. Metodología", S["h1"]))

    story.append(Paragraph("4.1. Origen y metadatos de los datos", S["h2"]))
    story.append(Paragraph(
        "Los datos provienen del conjunto público <i>UFO Sightings (approx 100,000)</i> "
        "del repositorio Kaggle (<i>rishidamarla/ufo-sightings-approx-100000</i>), "
        "recopilado originalmente por el <i>National UFO Reporting Center</i> (NUFORC) "
        "entre 1906 y 2014. El conjunto contiene aproximadamente 100.000 registros de "
        "avistamientos reportados en Estados Unidos, con georreferenciación por "
        "ciudad, estado y coordenadas. La descarga se realiza de forma reproducible "
        "mediante la librería <i>kagglehub</i> con el adaptador de Pandas. La tabla "
        "siguiente resume los metadatos principales:", S["normal"]))
    story.append(Spacer(1, 6))
    meta = [
        ["Variable", "Tipo", "Descripción"],
        ["datetime", "Fecha/hora", "Fecha y hora del avistamiento (texto, a convertir)"],
        ["city", "Texto", "Ciudad del avistamiento"],
        ["state", "Texto", "Estado de Estados Unidos"],
        ["country", "Texto", "País (predominantemente “us”)"],
        ["shape", "Categórica nominal", "Forma reportada: luz, esfera, disco, triángulo, etc."],
        ["duration (seconds)", "Continua (VD)", "Duración reportada en segundos"],
        ["duration (hours/min)", "Texto", "Duración reportada en formato libre del testigo"],
        ["comments", "Texto", "Comentario del testigo (texto no estructurado)"],
        ["date posted", "Fecha", "Fecha de publicación del reporte"],
        ["latitude / longitude", "Continua", "Coordenadas geográficas del avistamiento"],
    ]
    story.append(_tabla(meta, [1.5 * inch, 1.2 * inch, 3.8 * inch]))
    story.append(Paragraph(
        "<i>Nota.</i> La variable dependiente es <i>duration (seconds)</i>; la demora "
        "en el reporte se deriva como <i>date posted − datetime</i> (en días).",
        S["tabla_nota"]))

    story.append(Paragraph("4.2. Idoneidad de los datos", S["h2"]))
    story.append(Paragraph(
        "El conjunto es adecuado para responder la pregunta problema por cuatro "
        "razones. Primero, su <b>volumen</b> (~100.000 registros) garantiza potencia "
        "estadística suficiente para detectar efectos pequeños en modelos "
        "multinivel. Segundo, su <b>cobertura temporal</b> (1906–2014) permite "
        "analizar estacionalidad, tendencias y el efecto del marco histórico y "
        "mediático. Tercero, su <b>georreferenciación</b> (estado, coordenadas) "
        "posibilita el contraste de la hipótesis de sesgo poblacional mediante "
        "merges externos con el censo de Estados Unidos. Cuarto, al tratarse de "
        "<b>datos de ciencia ciudadana</b>, incorpora de manera natural los sesgos "
        "de reporte que constituyen precisamente el objeto de estudio: el interés no "
        "es el fenómeno físico, sino el fenómeno observacional y social del reporte.",
        S["normal"]))

    story.append(Paragraph("4.3. Método estadístico (supervisado)", S["h2"]))
    story.append(Paragraph(
        "El análisis emplea un método <b>supervisado</b>, dado que existe una "
        "variable dependiente cuantitativa —la duración reportada— y un conjunto de "
        "predictores derivados de las hipótesis. La estrategia combina regresión "
        "lineal múltiple para la duración, un modelo jerárquico log-lineal de "
        "Poisson para la frecuencia de reportes, y contrastes no paramétricos para "
        "las hipótesis de forma y estacionalidad. El modelo lineal de referencia es:",
        S["normal"]))
    story.append(Paragraph(
        "y<sub>i</sub> = β<sub>0</sub> + β<sub>1</sub>·demora<sub>i</sub> + "
        "β<sub>2</sub>·forma<sub>i</sub> + β<sub>3</sub>·mes<sub>i</sub> + ε<sub>i</sub>",
        S["ecuacion"]))
    story.append(Paragraph(
        "donde <i>y<sub>i</sub></i> es la duración reportada (en transformación "
        "logarítmica para estabilizar la varianza), <i>demora<sub>i</sub></i> los "
        "días entre el avistamiento y el reporte, y ε<sub>i</sub> el error. Dado el "
        "carácter jerárquico de los datos (reportes anidados en condados, estados y "
        "años), la frecuencia de reportes se modela con un modelo log-lineal "
        "multinivel de Poisson:", S["normal"]))
    story.append(Paragraph(
        "log(λ<sub>ij</sub>) = X<sub>ij</sub>·β + u<sub>j</sub>,   "
        "u<sub>j</sub> ~ N(0, σ<sup>2</sup><sub>u</sub>)", S["ecuacion"]))
    story.append(Paragraph(
        "con λ<sub>ij</sub> el número esperado de reportes en la unidad <i>j</i> "
        "(estado o año), X<sub>ij</sub> los predictores (población, mes, proxy "
        "mediático) y u<sub>j</sub> el efecto aleatorio que captura la "
        "heterogeneidad no observada. Para contrastar la hipótesis H1 (diferencias "
        "de duración entre formas reportadas) se emplea la prueba no paramétrica de "
        "Kruskal-Wallis:", S["normal"]))
    story.append(Paragraph(
        "H = [12 / (N(N+1))] · Σ<sub>j</sub> (R<sub>j</sub><sup>2</sup> / "
        "n<sub>j</sub>) − 3(N+1)", S["ecuacion"]))
    story.append(Paragraph(
        "donde R<sub>j</sub> es la suma de rangos del grupo <i>j</i> y N el total de "
        "observaciones; esta prueba no supone normalidad en la duración, que "
        "presenta una distribución fuertemente sesgada. La estacionalidad (H2) se "
        "evalúa con descomposición STL de las series mensuales y semanales. La "
        "validación final del modelo integrador se realiza con validación cruzada y "
        "análisis de residuos, incluyendo la comparación de la hipótesis nula con "
        "datos simulados.", S["normal"]))

    # ============================ 5. PRODUCTOS Y SUSTENTACIÓN ============================
    story.append(PageBreak())
    story.append(Paragraph("5. Productos de la actividad y sustentación", S["h1"]))
    story.append(Paragraph(
        "La actividad exige dos entregables. El primero es el presente documento en "
        "normas APA, que compila la pregunta problema, los objetivos, el cronograma "
        "y la metodología de la fase de investigación. El segundo es un video de "
        "sustentación de máximo 5 minutos, publicado en una plataforma en línea de "
        "acceso libre (por ejemplo, YouTube), que expone los aspectos centrales del "
        "proyecto y vincula a todos los participantes del equipo: Alejandro "
        "Quintero Ruiz y Pablo Stevens Casilimas. El video debe reflejar la "
        "pregunta problema, los objetivos, el cronograma y el método estadístico "
        "descritos en este documento, con una duración que no supere los cinco "
        "minutos.", S["normal"]))

    # ============================ REFERENCIAS ============================
    story.append(PageBreak())
    story.append(Paragraph("Referencias", S["h1"]))
    refs = [
        "Bird, T. J., Bates, A. E., Lefcheck, J. S., Hill, N. A., Thomson, R. J., "
        "Edgar, G. J., … Frusher, S. (2014). Statistical solutions for error and "
        "bias in global citizen science datasets. <i>Biological Conservation, "
        "173</i>, 144–154.",
        "Cha0smagick. (2026). <i>Video-1-politecnico-IIsem-investigacion-"
        "innovacion-politecnico</i> [Repositorio del proyecto]. GitHub. "
        "<link href='https://github.com/Cha0smagick/Video-1-politecnico-"
        "IIsem-investigacion-innovacion-politecnico' color='#0563C1'><u>"
        "https://github.com/Cha0smagick/Video-1-politecnico-IIsem-"
        "investigacion-innovacion-politecnico</u></link>",
        "Farrell, G., &amp; Pease, K. (2007). The sting in the tail: Seasonal crime "
        "patterns. En G. Farrell, K. Bowers, S. Johnson &amp; M. Townsley (Eds.), "
        "<i>Imagination for crime prevention: Essays in honour of Ken Pease</i> "
        "(pp. 37–53). Criminal Justice Press.",
        "Hynek, J. A. (1972). <i>The UFO experience: A scientific inquiry</i>. Henry "
        "Regnery.",
        "Kahneman, D., &amp; Tversky, A. (1973). On the psychology of prediction. "
        "<i>Psychological Review, 80</i>(4), 237–251.",
        "Kasperson, R. E., Renn, O., Slovic, P., Brown, H. S., Emel, J., Goble, R., "
        "… Ratick, S. (1988). The social amplification of risk: A conceptual "
        "framework. <i>Risk Analysis, 8</i>(2), 177–187.",
        "Loftus, E. F. (2005). Planting misinformation in the human mind: A 30-year "
        "investigation of the malleability of memory. <i>Learning &amp; Memory, "
        "12</i>(4), 361–366.",
        "National UFO Reporting Center. (2014). <i>NUFORC database</i>. "
        "https://nuforc.org",
        "Rishidamarla. (2018). <i>UFO sightings (approx 100,000)</i> [Conjunto de "
        "datos]. Kaggle. https://www.kaggle.com/datasets/rishidamarla/"
        "ufo-sightings-approx-100000",
        "Sturrock, P. A. (1999). <i>The UFO enigma: A new review of the physical "
        "evidence</i>. Warner Books.",
        "Westrum, R. (1977). Social intelligence about anomalies: The case of UFOs. "
        "<i>Social Studies of Science, 7</i>(3), 271–302.",
    ]
    for r in refs:
        story.append(Paragraph(r, S["ref"]))

    doc.build(story, onFirstPage=_pagina, onLaterPages=_pagina)
    print("PDF generado:", OUT)


if __name__ == "__main__":
    main()