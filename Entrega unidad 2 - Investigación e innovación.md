# 

# 

# 

# 

# 

# POLITÉCNICO GRAN COLOMBIANO

# Facultad de Ingeniería y Ciencias Básicas

# 

# 

Avistamientos de Objetos Voladores No Identificados en Estados Unidos (1906–2014): Factores físicos, geográficos y psicosociales que explican la duración y la frecuencia de los reportes   
 Alejandro Quintero Ruiz,  Pablo Stevens Casilimas   
Maestría en Analítica de datos Unidad 2 \- Investigación e Innovación   
Agosto de 2026

# 

# 

[**Resumen	3**](#resumen)

[**1\.  Pregunta problema	4**](#1.-pregunta-problema)

[**2\.  Objetivos	5**](#2.-objetivos)

[2.1.  Objetivos generales	5](#2.1.-objetivos-generales)

[2.2.  Objetivos específicos	5](#2.2.-objetivos-específicos)

[**3\.  Cronograma	6**](#3.-cronograma)

[**4\. Metodología	8**](#4.-metodología)

[4.1  Origen y metadatos de los datos	8](#4.1-origen-y-metadatos-de-los-datos)

[4.2  Idoneidad de los datos	9](#4.2-idoneidad-de-los-datos)

[4.3  Método estadístico (supervisado)	9](#4.3-método-estadístico-\(supervisado\))

[**5\.   Productos de la actividad y sustentación	11**](#5.-productos-de-la-actividad-y-sustentación)

[**Referencias	12**](#referencias)

# 

# **Resumen** {#resumen}

#   {#2.1.-objetivos-generales}

Los avistamientos de objetos voladores no identificados (OVNI) constituyen un fenómeno observacional y social cuantificable: el interés no es validar la existencia física de tales objetos, sino modelar el proceso del reporte. Este proyecto analiza el conjunto de datos *UFO Sightings* (\~100.000 registros de la red NUFORC, 1906–2014, publicados en Kaggle) para responder qué factores físicos, geográficos y psicosociales explican la duración y la frecuencia de los avistamientos reportados en Estados Unidos. Se formulan cuatro hipótesis sustentadas en la literatura: la forma reportada influye en la duración percibida; existe estacionalidad y dependencia del calendario; la geografía refleja un sesgo de reporte asociado a la densidad poblacional; y la demora en el reporte distorsiona la duración por memoria reconstructiva. El sistema se aborda como un sistema complejo adaptativo, lo que exige un enfoque jerárquico multinivel y de series temporales. Se definen dos objetivos generales y nueve objetivos específicos operativos, un cronograma realista de diez semanas y un método estadístico supervisado: regresión lineal múltiple y un modelo log-lineal multinivel de Poisson con efectos aleatorios por estado y año, complementado con contrastes no paramétricos, descomposición estacional y validación cruzada.

Palabras clave: avistamientos OVNI; sistema complejo adaptativo; modelo multinivel; ciencia ciudadana; sesgo de reporte.

# 

# **1\.  Pregunta problema**  {#1.-pregunta-problema}

# **¿Qué factores —físicos, geográficos y psicosociales— explican la duración y la frecuencia de los avistamientos de objetos voladores no identificados (OVNI) reportados en los Estados Unidos entre 1906 y 2014?** {#2.1.-objetivos-generales}

El problema es doble. En primer lugar, es descriptivo: caracterizar la distribución espacio-temporal de los \~100.000 avistamientos (dónde, cuándo, con qué forma y duración se reportan). En segundo lugar, es explicativo: determinar qué variables —forma reportada, estacionalidad, densidad poblacional y demora en el reporte— tienen poder explicativo real sobre la duración reportada del avistamiento, que constituye la variable dependiente del estudio.  
El sistema se modela como un sistema complejo adaptativo con cinco rasgos identificados: emergencia (los patrones agregados, como las olas de avistamientos, surgen de decisiones individuales de reportar); retroalimentación (la cobertura mediática amplifica los reportes, que a su vez generan más cobertura); no linealidad (un evento trivial, como un meteoro, puede desencadenar una ola masiva de reportes); agentes heterogéneos (testigos con distinta percepción, cultura y motivación); y autoorganización (las oleadas se forman sin coordinador central).  
Los elementos propios del problema —dentro del sistema analizable— son la duración reportada (variable dependiente), la forma reportada, la fecha y hora, la ubicación geográfica, la demora en el reporte y el comentario del testigo. Los elementos contextuales —fuera del dataset, pero moduladores— son la densidad poblacional, el clima y la visibilidad, la cobertura mediática y la cultura popular, los eventos astronómicos, el marco histórico y la disponibilidad de testigos. El contexto no es ruido: es parte del mecanismo generador de los datos.

# 

# **2\.  Objetivos**  {#2.-objetivos}

## **2.1.**  **Objetivos generales**  {#2.1.-objetivos-generales}

OG1. Caracterizar la distribución espacio-temporal de los avistamientos OVNI reportados en Estados Unidos entre 1906 y 2014 e identificar los factores físicos, geográficos y psicosociales que explican su duración y su frecuencia, desde el enfoque de un sistema complejo adaptativo.  
OG2. Construir un modelo estadístico jerárquico (multinivel log-lineal) que integre los predictores derivados de las hipótesis H1 a H4 para explicar la duración y la frecuencia de los reportes, controlando los sesgos de reporte de origen poblacional, calendario y mediático.

## **2.2.**  **Objetivos específicos**  {#2.2.-objetivos-específicos}

Cada objetivo específico constituye una tarea operativa con un producto entregable asociado (ver cronograma en la sección 3):  
OE1. Descargar el conjunto de datos mediante *kagglehub* y ejecutar el análisis exploratorio de datos (estructura, tipos, valores nulos y valores atípicos de la duración).  
OE2. Limpiar y transformar los datos: corregir el tipo de *datetime*, eliminar duraciones imposibles e imputar o eliminar coordenadas nulas.  
OE3. Derivar las variables analíticas: temporada, mes, día de la semana, hora, días de demora entre el avistamiento y el reporte, y tasa de reportes por 100.000 habitantes.  
OE4. Enriquecer el dataset con el merge externo de densidad poblacional por estado (censo de Estados Unidos) y con un proxy de cobertura mediática.  
OE5. Contrastar H1: aplicar ANOVA/Kruskal-Wallis y regresión de la duración sobre la forma reportada.  
OE6. Contrastar H2: descomposición estacional (STL) y prueba de Kruskal-Wallis por mes y día de la semana.

OE7. Contrastar H3: correlación entre reportes y población por estado y análisis de residuos tras controlar la población.  
OE8. Contrastar H4: regresión de la duración sobre los días de demora, controlando por forma reportada y temporada.  
OE9. Ajustar y validar el modelo integrador multinivel log-lineal (reporte → condado

→ estado → año) con validación cruzada y análisis de residuos, y elaborar el documento final en normas APA junto con el video de sustentación (máximo 5 minutos) que vincule a todos los integrantes del equipo.

#    **3\.**  **Cronograma** {#3.-cronograma}

   
La programación propuesta cubre diez semanas a partir del inicio del semestre (agosto de 2026). Cada objetivo específico se asocia con semanas de ejecución y un producto entregable verificable: 

| Objetivo específico | Semanas | Producto entregable |
| :---- | :---- | :---- |
| OE1. Descarga y EDA inicial | 1 | Informe de EDA: estructura, tipos, nulos y valores atípicos |
| OE2. Limpieza y transformación | 2–3 | Dataset limpio: datetime corregido, duraciones válidas, coordenadas tratadas |
| OE3. Variables derivadas | 3 | Temporada, mes, día, hora, demora en días y tasa por 100.000 hab. |
| OE4. Enriquecimiento contextual | 4 | Dataset con densidad poblacional por estado y proxy de cobertura mediática |
| OE5. Contraste H1 (forma → duración) | 4–5 | Resultados ANOVA/Kruskal-Wallis y regresión, con gráficos |
| OE6. Contraste H2 (estacionalidad) | 5 | Descomposición STL y pruebas por mes y día de la semana |
| OE7. Contraste H3 (población → reportes) | 6 | Correlación reportes-población y tasas por 100.000 habitantes |
| OE8. Contraste H4 (demora → duración) | 6–7 | Regresión duración \~ demora con controles |
| OE9. Modelo multinivel y validación | 7–8 | Modelo log-lineal multinivel ajustado, validación cruzada y residuos |
| OE9. Documento final y video | 9–10 | Documento en normas APA y video de sustentación (≤ 5 min) publicado |

# *Nota.* La duración de cada tarea contempla tiempos de revisión, reprocesamiento de datos y ajuste de resultados entre los dos integrantes del equipo.

# 

# **4\. Metodología**  {#4.-metodología}

## **4.1  Origen y metadatos de los datos**  {#4.1-origen-y-metadatos-de-los-datos}

Los datos provienen del conjunto público *UFO Sightings (approx 100,000)* del repositorio Kaggle (*rishidamarla/ufo-sightings-approx-100000*), recopilado originalmente por el *National UFO Reporting Center* (NUFORC) entre 1906 y 2014\. El conjunto contiene aproximadamente 100.000 registros de avistamientos reportados en Estados Unidos, con georreferenciación por ciudad, estado y coordenadas. La descarga se realiza de forma reproducible mediante la librería *kagglehub* con el adaptador de Pandas. La tabla siguiente resume los metadatos principales:

| Variable | Tipo | Descripción |
| :---- | ----- | ----- |
| datetime | Fecha/hora | Fecha y hora del avistamiento (texto, a convertir) |
| city | Texto | Ciudad del avistamiento |
| state | Texto | Estado de Estados Unidos |
| country | Texto | País (predominantemente “us”) |
| shape | Categórica nominal | Forma reportada: luz, esfera, disco, triángulo, etc. |
| duration (seconds) | Continua (VD) | Duración reportada en segundos |
| duration (hours/min) | Texto | Duración reportada en formato libre del testigo |
| comments | Texto | Comentario del testigo (texto no estructurado) |
| date posted | Fecha | Fecha de publicación del reporte |
| latitude / longitude | Continua | Coordenadas geográficas del avistamiento |

*Nota.* La variable dependiente es *duration (seconds)*; la demora en el reporte se deriva como *date posted − datetime* (en días).

## 

## **4.2  Idoneidad de los datos** {#4.2-idoneidad-de-los-datos}

   
El conjunto es adecuado para responder la pregunta problema por cuatro razones. Primero, su **volumen** (\~100.000 registros) garantiza potencia estadística suficiente para detectar efectos pequeños en modelos multinivel. Segundo, su **cobertura temporal** (1906–2014) permite analizar estacionalidad, tendencias y el efecto del marco histórico y

mediático. Tercero, su **georreferenciación** (estado, coordenadas) posibilita el contraste de la hipótesis de sesgo poblacional mediante merges externos con el censo de Estados Unidos. Cuarto, al tratarse de **datos de ciencia ciudadana**, incorpora de manera natural los sesgos de reporte que constituyen precisamente el objeto de estudio: el interés no es el fenómeno físico, sino el fenómeno observacional y social del reporte.

## **4.3**  **Método estadístico (supervisado)**  {#4.3-método-estadístico-(supervisado)}

El análisis emplea un método **supervisado**, dado que existe una variable dependiente cuantitativa —la duración reportada— y un conjunto de predictores derivados de las hipótesis. La estrategia combina regresión lineal múltiple para la duración, un modelo jerárquico log-lineal de Poisson para la frecuencia de reportes, y contrastes no paramétricos para las hipótesis de forma y estacionalidad. El modelo lineal de referencia es:

                          ![][image1]

donde *yi* es la duración reportada (en transformación logarítmica para estabilizar la varianza), *demorai* los días entre el avistamiento y el reporte, y εi el error. Dado el carácter jerárquico de los datos (reportes anidados en condados, estados y años), la frecuencia de reportes se modela con un modelo log-lineal multinivel de Poisson:

![][image2]

con λij el número esperado de reportes en la unidad *j* (estado o año), Xij los predictores (población, mes, proxy mediático) y uj el efecto aleatorio que captura la heterogeneidad no observada. Para contrastar la hipótesis H1 (diferencias de duración entre formas reportadas) se emplea la prueba no paramétrica de Kruskal-Wallis:

![][image3]

donde Rj es la suma de rangos del grupo *j* y N el total de observaciones; esta prueba no supone normalidad en la duración, que presenta una distribución fuertemente sesgada. La

estacionalidad (H2) se evalúa con descomposición STL de las series mensuales y semanales. La validación final del modelo integrador se realiza con validación cruzada y análisis de residuos, incluyendo la comparación de la hipótesis nula con datos simulados.

# **5\.   Productos de la actividad y sustentación**  {#5.-productos-de-la-actividad-y-sustentación}

La actividad exige dos entregables. El primero es el presente documento en normas APA, que compila la pregunta problema, los objetivos, el cronograma y la metodología de la fase de investigación. El segundo es un video de sustentación de máximo 5 minutos, publicado en una plataforma en línea de acceso libre (por ejemplo, YouTube), que expone los aspectos centrales del proyecto y vincula a todos los participantes del equipo: Alejandro Quintero Ruiz y Pablo Stevens Casilimas. El video debe reflejar la pregunta problema, los objetivos, el cronograma y el método estadístico descritos en este documento, con una duración que no supere los cinco minutos.

# 

# 

# 

# 

# 

# 

# 

# 

# 

 

# **Referencias** {#referencias}

Bird, T. J., Bates, A. E., Lefcheck, J. S., Hill, N. A., Thomson, R. J., Edgar, G. J., … Frusher,  
S. (2014). Statistical solutions for error and bias in global citizen science datasets.  
Biological Conservation, 173, 144–154.  
Farrell, G., & Pease, K. (2007). The sting in the tail: Seasonal crime patterns. En G. Farrell, K. Bowers, S. Johnson & M. Townsley (Eds.), Imagination for crime prevention: Essays in honour of Ken Pease (pp. 37–53). Criminal Justice Press.  
Hynek, J. A. (1972). The UFO experience: A scientific inquiry. Henry Regnery.  
Kahneman, D., & Tversky, A. (1973). On the psychology of prediction. Psychological Review, 80(4), 237–251.  
Kasperson, R. E., Renn, O., Slovic, P., Brown, H. S., Emel, J., Goble, R., … Ratick, S. (1988). The social amplification of risk: A conceptual framework. Risk Analysis, 8(2), 177–187.  
Loftus, E. F. (2005). Planting misinformation in the human mind: A 30-year investigation of the malleability of memory. Learning & Memory, 12(4), 361–366.  
National UFO Reporting Center. (2014). NUFORC database. [https://nuforc.org](https://nuforc.org/)  
Rishidamarla. (2018). UFO sightings (approx 100,000) \[Conjunto de datos\]. Kaggle. [https://www.kaggle.com/datasets/rishidamarla/ufo-sightings-approx-100000](https://www.kaggle.com/datasets/rishidamarla/ufo-sightings-approx-100000)  
Sturrock, P. A. (1999). The UFO enigma: A new review of the physical evidence. Warner Books.  
Westrum, R. (1977). Social intelligence about anomalies: The case of UFOs. Social Studies of Science, 7(3), 271–302.

[image1]: <data:image/png;base64,iVBORw0KGgoAAAANSUhEUgAAAS4AAAAdCAIAAACbuxajAAAQgklEQVR4Xu3b+bPV8x8HcH+LGMOYmBiNZRh74lvImmTJEllyKYXcpMVWJOVmKUlowbVEWdO1hJArV+labiTZdyKd72M+75njeJ/P59xzT0edMef1w51Pn8/78/68lufztXzOp+1ydalLXWpAtotP1KUuddkWUqdiXepSExJTcaeddorO1KUuddkKUqdiXepSE7I1qLh58+a33357ypQpjY2Nd9xxR3t7+19//RUvqkg2bty4dOnSG2+8ccyYMQ888MC6deviFZ2JW+bPn9/S0vLLL7/E12pYuPSDDz648847R48efdttt61YsWLTpk3xogz5448/li9ffvPNN1933XUvvPDCr7/+Gq+oAfnkk0/uuece1t1yyy3Lli37888/4xX/OdkaVFyzZk1DQ8N5553Hs/37958wYcLatWvjRRXJSy+9dP7551944YWjRo066aSTQPPbb7+NF2ULFE6bNm333XcfO3bsN998E1+uYfn000/Hjx9/+umnc+mgQYNGjBjR1tYWL8qQN9988/rrr7/iiivEYvjw4TJjvGJby4YNGyTuU045Re4Gm4suuuitt96KF/3nZGtQ8cEHH8STxx577IcffpCMTz75ZBSKF2UIzK1evfrHH3+MLyQCjmeeeearr76KSJdccskFF1zw/vvvx4uy5bfffnv00Uf32muvK6+8staoqHax5aOPPoovJPLss8+edtpp06dP//777+fMmcOlCxYsiBeliX5k6tSpfLVq1arXX3990aJF69evjxf9+6LKffjhh1nBeu21184++2z5gnULFy5knSQbL9p28tlnn73xxhvx2S2WmIrHHntsdGbLZfLkyYMHD5aMHc+YMQNhyrfEyhJwAalhw4Z1dHRo2GRQmT4Lu1miMJ511lk1SEUN8xNPPPHiiy/GFxKZN28esPKMY8uGDBny5JNPxovShL1XXXWVOiMtxte2okiCemM0iy8k8swzz8iwBgfHBhDWyebxom0nSvTdd98dn91iiakIlEqNhmfu3LlfffWVIWTixIm33357akv53HPPXXvttSOKBID4Or/MDtpInp09e/bAgQObmprsXLBNKSlNRa2pFuuhhx5SHwTPuFjm5KOPVaX1pdJt7969AxWlakOU0WvcuHHNzc1ffvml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>

[image2]: <data:image/png;base64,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>

[image3]: <data:image/png;base64,iVBORw0KGgoAAAANSUhEUgAAARoAAAAoCAIAAACuFKL/AAAQMklEQVR4Xu3cZ7BUxdYG4PtfS39oqVXGMlPmUJZKoSDHLAZMKComDIBiACWUgoiIiCBJzApmFBMoYg5HMAAiIGJGRREETCAGYL7nm7723e49Z84cz+C9Uvv9cWp27969u9da77tW9wz8q5AjR44q4V/phhw5cvxV5HTKkaNqyOmUI0fVkNMpR46qIadTjhxVQ06nHDmqhpxOOUpg+fLlc+fOnTZt2qxZsxYtWrRq1ap0jxylkNMpRxorV66cOXNmjx49mjdvXlNTM3z48O+//z7dKUcp5HTKkcYvv/wyderU2traefPmDRw4sHXr1hMnTkx3ylEKOZ1ylMOkSZMuueSSBx98MH0jRynkdMpRDq+88kq/fv3eeOON9I0cpZDTKUedWLZs2SOPPDJ69Ohff/01fS9HKfzddFqyZMmsWbPefvvt995774cffkjfbiC+++67H3/8MXvuZOSFCxcuX7481V4XGtq/Evz+++/ffvutGYbppS7hq6++mjJlClN89tlntit/erjaML4FNuhE4bfffrODGjdu3Jdffpm+V4QxDVi50fRkAf5K36gSfv755wULFvz000/pG43AihUruMyw2RgriXJ0Mr85c+a8/QcWL17MIh988EFsWbRoUfqZ+kDtmjZt2qRJk5NPPvmtt94qFL0yf/78Tz/9NGmIpUuXfvzxx++88877779vPStXrvzPEAk8+uijqhGOTzaa1QMPPHDjjTc+88wzJmmE6ELWEbth8t4YQsG6HnroIf0nTJigffbs2ZHn+s+dOzf0/+STTxgkviULd0XeF198QdQLRarT9bvvvvubb77hDJf33HPPXXfdZbHBN7feeuvee++92WabtW/f3qxSo5WEiVnOH+b/N2bMmFHeEZY5efLk4cOHP/bYYzqHpzB52rRpRhPiWfMyqfWyrb8cZEXZPiIB2XRItdcFlrT8MWPGkNT0vcoQzMhB06dPZ7EkkwXP888/P2DAgLFjxwabWFe4Zeb4EFZtveX5Jg/zl8FDDFj4xIkTBw4cKFoqYVQ5OrHUWWedtd5666299trbbbedcT///PNzzz13/fXXX2uttbbddtunnnoqa+XyQCdb2zfffDO2INXFF198wgkncF5osaQXX3yxQ4cOzZo1a9GixciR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>