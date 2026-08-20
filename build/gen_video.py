# -*- coding: utf-8 -*-
"""Pipeline video OVNI: narración edge-tts -> escenas mp4 (img+audio) -> concat -> verificación."""
import os, subprocess, sys, json

BASE = os.path.dirname(os.path.abspath(__file__))
IMG = os.path.join(BASE, "img")
AUD = os.path.join(BASE, "audio")
SCN = os.path.join(BASE, "scenes")
ROOT = os.path.dirname(BASE)  # carpeta del proyecto
OUT = os.path.join(ROOT, "Avistamientos_OVNI_video_final.mp4")
EDGE = r"C:\Users\USER\AppData\Local\Programs\Python\Python312\Scripts\edge-tts.exe"
VOICE = "es-CO-SalomeNeural"
FPS = 30

# duración objetivo por escena (s); suma = 230 s -> dentro de 3:30-4:00
TARGET = [12, 18, 18, 22, 20, 18, 20, 20, 24, 22, 20, 16]

NARR = {
1: "Politécnico Grancolombiano. Avistamientos OVNI: ¿fenómeno físico o fenómeno social? Investigación de Alejandro Quintero Ruiz y Pablo Stevens Casilimas.",
2: "Cerca de cien mil avistamientos de objetos no identificados fueron reportados en Estados Unidos entre mil novecientos seis y dos mil catorce, recopilados por la red NUFORC. Un conjunto de datos público en Kaggle que combina fecha, lugar, forma y duración de cada avistamiento. Ese es nuestro punto de partida.",
3: "¿Qué factores explican la duración y la frecuencia de los reportes? ¿Son fenómenos físicos reales, o el resultado de procesos sociales y psicológicos? Esa es la pregunta central de nuestra investigación, y nuestro objetivo es responderla con evidencia cuantitativa.",
4: "La variable dependiente es la duración del avistamiento en segundos. Las variables independientes incluyen la forma reportada del objeto, la fecha y el lugar del evento, y la demora entre el avistamiento y su reporte. También consideramos la densidad poblacional de cada región.",
5: "Primera hipótesis: la forma reportada influye en la duración percibida. Según Hynek y Sturrock, las luces distantes se reportan en segundos, mientras que los objetos con estructura se reportan en minutos. La forma sería un indicador de la percepción, no del origen.",
6: "Segunda hipótesis: los reportes son estacionales. Sturrock, y Farrell y Pease, documentan picos en julio y agosto, en fines de semana y en horas nocturnas. Más testigos disponibles, más oportunidades de observar.",
7: "Tercera hipótesis: la distribución geográfica refleja un sesgo de reporte. Westrum y Bird sugieren que las zonas más pobladas registran más avistamientos, no porque ocurran más, sino porque hay más personas dispuestas a reportarlos.",
8: "Cuarta hipótesis: la demora en el reporte distorsiona el recuerdo. Loftus, y Kahneman y Tversky, muestran que la memoria es reconstructiva: a mayor demora, mayor imprecisión en la duración reportada. Por eso medimos la demora entre el evento y su reporte.",
9: "El diagrama integra el problema. En el centro está la duración reportada, nuestra variable dependiente. La rodean los elementos propios: forma, fecha, lugar y demora. En el anillo externo, los elementos contextuales: población, medios, clima, cultura, astronomía e historia. El contexto modula la percepción y el reporte.",
10: "El fenómeno es un sistema complejo adaptativo. Emergen olas de reportes sin coordinación central, la cobertura mediática retroalimenta el interés, y pequeñas variaciones producen efectos no lineales. Por eso proponemos un enfoque multinivel que combine lo físico, lo social y lo psicológico.",
11: "La metodología combina análisis exploratorio y limpieza de datos, pruebas de hipótesis mediante análisis de varianza y series temporales, y un modelo multinivel que estima la duración controlando por población y contexto.",
12: "Los avistamientos OVNI no son solo luces en el cielo: son un espejo de cómo percibimos, recordamos y reportamos lo desconocido. Gracias por su atención. Maestría en Analítica de Datos, Politécnico Grancolombiano.",
}

def run(cmd, **kw):
    r = subprocess.run(cmd, capture_output=True, text=True, **kw)
    if r.returncode != 0:
        print("ERROR:", " ".join(cmd)); print(r.stderr[-2000:]); sys.exit(1)
    return r

def audio_dur(path):
    r = subprocess.run(["ffprobe","-v","error","-show_entries","format=duration","-of","json",path],
                       capture_output=True, text=True)
    return float(json.loads(r.stdout)["format"]["duration"])

def main():
    os.makedirs(AUD, exist_ok=True); os.makedirs(SCN, exist_ok=True)
    durs = []
    for n in range(1, 13):
        mp3 = os.path.join(AUD, f"escena{n}.mp3")
        run([EDGE, "--voice", VOICE, "--text", NARR[n], "--write-media", mp3])
        d = audio_dur(mp3)
        durs.append(d)
        print(f"audio escena{n}: {d:.1f}s  (objetivo {TARGET[n-1]}s)")
    print("----")
    # duración por escena = máx(objetivo, audio + 0.5s)
    scene_durs = [max(TARGET[i], durs[i] + 0.5) for i in range(12)]
    total = sum(scene_durs)
    print(f"total planificado: {total:.1f}s  ({total/60:.2f} min)  [limite 210-240s]")
    if total > 240:
        print("ADVERTENCIA: excede 4:00"); sys.exit(1)
    # construir escenas
    lines = []
    for n in range(1, 13):
        img = os.path.join(IMG, f"escena{n}.png")
        mp3 = os.path.join(AUD, f"escena{n}.mp3")
        out = os.path.join(SCN, f"escena{n}.mp4")
        sd = scene_durs[n-1]
        cmd = ["ffmpeg","-y","-loop","1","-i",img,"-i",mp3,
               "-vf",f"scale=1920:1080","-af",f"apad=whole_dur={sd:.3f}",
               "-t",f"{sd:.3f}","-r",str(FPS),
               "-c:v","libx264","-tune","stillimage","-pix_fmt","yuv420p",
               "-c:a","aac","-b:a","192k","-shortest",out]
        run(cmd)
        lines.append(f"file '{out.replace(chr(92), '/')}'")
        print(f"escena{n}: {sd:.1f}s -> mp4 OK")
    lst = os.path.join(SCN, "lista.txt")
    with open(lst, "w", encoding="utf-8") as f:
        f.write("\n".join(lines) + "\n")
    run(["ffmpeg","-y","-f","concat","-safe","0","-i",lst,"-c","copy",OUT])
    final = audio_dur(OUT)
    print("----")
    print(f"FINAL: {OUT}")
    print(f"duracion final: {final:.1f}s ({final/60:.2f} min) -> {'OK' if 210 <= final <= 240 else 'FUERA DE RANGO'}")

if __name__ == "__main__":
    main()