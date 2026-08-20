# -*- coding: utf-8 -*-
"""Genera las 12 imagenes PNG 1920x1080 para el video OVNI (Politecnico Grancolombiano)."""
import math, random, os
from PIL import Image, ImageDraw, ImageFont

BASE = os.path.dirname(os.path.abspath(__file__))
IMG_DIR = os.path.join(BASE, "img")
os.makedirs(IMG_DIR, exist_ok=True)
def save(img, name):
    img.save(os.path.join(IMG_DIR, name))

W, H = 1920, 1080
NAVY   = (11, 16, 38)        # #0B1026
NAVY2  = (18, 26, 58)        # panel secundario
AMBER  = (245, 158, 11)      # #F59E0B
CYAN   = (6, 182, 212)       # #06B6D4
WHITE  = (240, 244, 255)
GREY   = (140, 150, 180)

FDIR = r"C:\Windows\Fonts"
F_BOLD = FDIR + r"\arialbd.ttf"
F_REG  = FDIR + r"\arial.ttf"
F_IT   = FDIR + r"\ariali.ttf"

def font(size, bold=True):
    return ImageFont.truetype(F_BOLD if bold else F_REG, size)

def canvas():
    img = Image.new("RGB", (W, H), NAVY)
    return img, ImageDraw.Draw(img)

def stars(d, n=60, seed=7):
    rnd = random.Random(seed)
    for _ in range(n):
        x, y = rnd.randint(0, W), rnd.randint(0, int(H*0.6))
        r = rnd.choice([1, 1, 2, 2, 3])
        c = rnd.choice([WHITE, CYAN, (170, 190, 230), (255, 230, 180)])
        d.ellipse([x, y, x+r*2, y+r*2], fill=c)

def panel(d, x, y, w, h, fill=NAVY2, outline=None, ow=3, r=24):
    d.rounded_rectangle([x, y, x+w, y+h], radius=r, fill=fill,
                        outline=outline, width=ow)

def accent_bar(d, y=0):
    d.rectangle([0, y, W, y+12], fill=AMBER)
    d.rectangle([0, y+12, W, y+18], fill=CYAN)

def bottom_bar(d, h=16):
    d.rectangle([0, H-h, W, H], fill=CYAN)
    d.rectangle([0, H-h, W, H-h+6], fill=AMBER)

def text_center(d, cx, cy, s, size, fill=WHITE, bold=True, maxw=None):
    f = font(size, bold)
    if maxw:
        while f.getlength(s) > maxw and size > 24:
            size -= 2
            f = font(size, bold)
    bbox = d.textbbox((0, 0), s, font=f)
    tw, th = bbox[2]-bbox[0], bbox[3]-bbox[1]
    d.text((cx-tw/2, cy-th/2), s, font=f, fill=fill)
    return tw, th

def text_left(d, x, y, s, size, fill=WHITE, bold=True):
    f = font(size, bold)
    d.text((x, y), s, font=f, fill=fill)

def wrap(d, s, size, maxw):
    words, lines, cur = s.split(), [], ""
    f = font(size)
    for w_ in words:
        t = (cur + " " + w_).strip()
        if f.getlength(t) > maxw and cur:
            lines.append(cur); cur = w_
        else:
            cur = t
    if cur: lines.append(cur)
    return lines

def draw_ship(d, cx, cy, s, tilt=0.0, fill=CYAN):
    """Nave tipo platillo: elipse superior + cuerpo + luz inferior."""
    x0, y0 = cx-s, cy-int(s*0.35)
    d.ellipse([x0, y0, cx+s, y0+int(s*0.7)], fill=fill)
    d.ellipse([cx-int(s*0.28), cy-int(s*0.18), cx+int(s*0.28), cy+int(s*0.32)], fill=AMBER)
    d.ellipse([cx-4, cy+int(s*0.22), cx+4, cy+int(s*0.42)], fill=WHITE)

def draw_ufo_scene(d, cx, cy):
    # haz de luz suave
    for i, a in enumerate([0.12, 0.16, 0.20]):
        d.line([cx, cy+40, cx-140, cy+340], fill=(6, 182, 212, 0), width=0)
    draw_ship(d, cx, cy, 90)

def draw_eye(d, cx, cy, r, outline=AMBER, w=6):
    d.ellipse([cx-r, cy-r, cx+r, cy+r], outline=outline, width=w)

def mountain(d, x, y, w, h, fill=NAVY2):
    d.polygon([(x, y), (x+w/2, y-h), (x+w, y)], fill=fill)

# ============ ESCENA 1 — PORTADA (obligatoria) ============
def escena1():
    img, d = canvas()
    stars(d, 70)
    # circulo institucional tipo insignia
    d.ellipse([W/2-150, 130, W/2+150, 430], outline=AMBER, width=6)
    d.ellipse([W/2-130, 150, W/2+130, 410], outline=CYAN, width=3)
    text_center(d, W/2, 270, "PG", 90, AMBER)
    text_center(d, W/2, 330, "Politecnico Grancolombiano", 26, WHITE)
    # titulo
    text_center(d, W/2, 560, "Avistamientos OVNI:", 92, WHITE)
    text_center(d, W/2, 670, "¿fenómeno físico o fenómeno social?", 56, AMBER)
    # autores
    panel(d, 260, 800, 1400, 150, NAVY2, AMBER, 3)
    text_center(d, W/2, 850, "Maestría en Analítica de Datos · Investigación e Innovación", 34, CYAN, maxw=1300)
    text_center(d, W/2, 905, "Alejandro Quintero Ruiz  ·  Pablo Stevens Casilimas", 40, WHITE, maxw=1300)
    accent_bar(d); bottom_bar(d)
    save(img, "escena1.png")

# ============ ESCENA 2 — EL DATO ============
def escena2():
    img, d = canvas()
    stars(d, 20)
    text_center(d, W/2, 130, "El dato", 90, WHITE)
    # grafica de barras ascendente
    panel(d, 160, 280, 700, 640, NAVY2, CYAN, 3)
    bars = [90, 160, 240, 320, 410, 520, 640]
    bx, bw = 250, 60
    for i, bh in enumerate(bars):
        col = AMBER if i == len(bars)-1 else CYAN
        d.rectangle([bx+i*90, 880-bh, bx+i*90+bw, 880], fill=col)
        text_center(d, bx+i*90+bw/2, 880-bh-30, str(10*(i+1))+"k", 22, GREY)
    d.line([220, 880, 860, 880], fill=GREY, width=4)
    text_center(d, 540, 930, "Avistamientos acumulados 1906–2014", 26, GREY, maxw=620)
    # tarjetas de datos
    cards = [("100.000", "registros"), ("1906–2014", "periodo"), ("NUFORC", "red de reporte")]
    x0 = 950
    for i, (num, lab) in enumerate(cards):
        cx = x0 + i*320
        panel(d, cx, 320, 250, 200, NAVY2, AMBER, 3)
        text_center(d, cx+125, 400, num, 44, AMBER, maxw=220)
        text_center(d, cx+125, 470, lab, 26, GREY)
    # laptop con icono de base de datos
    panel(d, 950, 620, 810, 300, NAVY2, CYAN, 3)
    d.rounded_rectangle([1050, 700, 1660, 820], radius=16, outline=WHITE, width=4)
    d.rectangle([1250, 840, 1460, 870], fill=GREY)
    for i in range(3):
        d.ellipse([1180, 735+i*30, 1210, 765+i*30], outline=CYAN, width=4)
    text_center(d, 1355, 900, "Kaggle · rishidamarla/ufo-sightings", 26, GREY)
    accent_bar(d); bottom_bar(d)
    save(img, "escena2.png")

# ============ ESCENA 3 — LA PREGUNTA ============
def escena3():
    img, d = canvas()
    stars(d, 40)
    # iconos orbitando
    icons = [(300, 260, "calendario"), (1620, 260, "ubicación"), (1620, 820, "reloj"), (300, 820, "forma")]
    for x, y, lab in icons:
        draw_eye(d, x, y, 70, CYAN if lab in ("calendario", "reloj") else AMBER)
        text_center(d, x, y, "?" if lab == "forma" else "•", 60, WHITE)
        text_center(d, x, y+105, lab, 26, GREY)
    # gran signo de interrogacion central
    d.ellipse([W/2-230, 330, W/2+230, 790], outline=AMBER, width=8)
    text_center(d, W/2, 560, "?", 300, WHITE)
    text_center(d, W/2, 220, "La pregunta", 70, WHITE)
    panel(d, 260, 860, 1400, 130, NAVY2, CYAN, 3)
    text_center(d, W/2, 925, "¿Qué factores explican la duración y la frecuencia de los reportes?", 36, WHITE, maxw=1320)
    accent_bar(d); bottom_bar(d)
    save(img, "escena3.png")

# ============ ESCENA 4 — VARIABLES ============
def escena4():
    img, d = canvas()
    stars(d, 20)
    text_center(d, W/2, 110, "Variables", 90, WHITE)
    # nodo central VD
    draw_eye(d, W/2, 470, 130, AMBER, 8)
    text_center(d, W/2, 430, "VD", 40, AMBER)
    text_center(d, W/2, 490, "duración (s)", 30, WHITE)
    # variables independientes
    vis = [(W/2-560, 180, "Forma", "shape"), (W/2+560, 180, "Fecha", "datetime"),
           (W/2-560, 780, "Lugar", "geografía"), (W/2+560, 780, "Demora", "reporte")]
    for x, y, lab, sub in vis:
        draw_eye(d, x, y, 110, CYAN, 6)
        text_center(d, x, y-10, lab, 34, WHITE)
        text_center(d, x, y+55, sub, 24, GREY)
        d.line([W/2, 470, x, y], fill=GREY, width=4)
    text_center(d, W/2, 260, "explicativas", 30, CYAN)
    text_center(d, W/2, 700, "explicada", 30, CYAN)
    accent_bar(d); bottom_bar(d)
    save(img, "escena4.png")

# ============ ESCENA 5 — H1 FORMA → DURACIÓN ============
def escena5():
    img, d = canvas()
    stars(d, 30)
    text_center(d, W/2, 110, "H1 · La forma reportada", 84, WHITE)
    # luz pequena (izq)
    d.ellipse([380, 430, 620, 670], fill=CYAN)
    text_center(d, 500, 760, "Luz distante", 32, GREY)
    text_center(d, 500, 810, "segundos", 40, WHITE)
    # triangulo grande (der)
    d.polygon([(1180, 700), (1460, 400), (1540, 700)], outline=AMBER, width=10)
    text_center(d, 1400, 760, "Objeto con estructura", 32, GREY)
    text_center(d, 1400, 810, "minutos", 40, WHITE)
    # cronometro central
    draw_eye(d, W/2, 540, 90, WHITE, 6)
    text_center(d, W/2, 540, "≠", 60, AMBER)
    text_center(d, W/2, 940, "Hynek (1972) · Sturrock (1999)", 30, CYAN)
    accent_bar(d); bottom_bar(d)
    save(img, "escena5.png")

# ============ ESCENA 6 — H2 ESTACIONALIDAD ============
def escena6():
    img, d = canvas()
    stars(d, 25)
    text_center(d, W/2, 110, "H2 · Estacionalidad", 84, WHITE)
    # calendario
    panel(d, 150, 260, 700, 620, NAVY2, CYAN, 3)
    for row in range(7):
        for col in range(5):
            d.rectangle([190+col*125, 360+row*72, 290+col*125, 430+row*72], outline=NAVY2)
    for col in range(7):
        d.rectangle([190+col*125, 360, 290+col*125, 430], fill=AMBER)
    text_center(d, 500, 300, "Julio", 40, AMBER)
    # grafica con pico en verano
    panel(d, 980, 260, 790, 620, NAVY2, AMBER, 3)
    months = ["E", "F", "M", "A", "M", "J", "J", "A", "S", "O", "N", "D"]
    heights = [40, 35, 45, 60, 90, 130, 150, 135, 80, 55, 40, 35]
    bw = 50
    for i, h in enumerate(heights):
        col = AMBER if i in (6, 7) else CYAN
        d.rectangle([1040+i*60, 790-h, 1040+i*60+bw, 790], fill=col)
        text_center(d, 1040+i*60+bw/2, 812, months[i], 20, GREY)
    text_center(d, 1375, 850, "Pico: julio–agosto", 30, WHITE)
    text_center(d, 960, 940, "Sturrock (1999) · Farrell & Pease (2007)", 30, CYAN)
    accent_bar(d); bottom_bar(d)
    save(img, "escena6.png")

# ============ ESCENA 7 — H3 POBLACIÓN → REPORTES ============
def escena7():
    img, d = canvas()
    stars(d, 15)
    text_center(d, W/2, 110, "H3 · Geografía y sesgo de reporte", 74, WHITE)
    # contorno EE.UU. simplificado
    d.rectangle([150, 320, 1150, 760], outline=GREY, width=6)
    # puntos con densidad
    rnd = random.Random(3)
    for _ in range(110):
        x, y = rnd.randint(180, 1120), rnd.randint(340, 740)
        r = rnd.choice([3, 3, 4, 5, 6])
        d.ellipse([x, y, x+r*2, y+r*2], fill=AMBER)
    # calor de costa
    for i in range(30):
        x, y = rnd.randint(150, 250), rnd.randint(330, 750)
        d.ellipse([x, y, x+10, y+10], fill=CYAN)
    text_center(d, 650, 830, "Estados Unidos · densidad de reportes", 30, GREY, maxw=900)
    # ecuacion
    panel(d, 1250, 380, 520, 300, NAVY2, AMBER, 3)
    text_center(d, 1510, 470, "más población", 40, WHITE)
    text_center(d, 1510, 540, "→", 60, CYAN)
    text_center(d, 1510, 610, "más reportes", 40, WHITE)
    text_center(d, 1510, 940, "Westrum (1977) · Bird et al. (2014)", 30, CYAN, maxw=500)
    accent_bar(d); bottom_bar(d)
    save(img, "escena7.png")

# ============ ESCENA 8 — H4 DEMORA → MEMORIA ============
def escena8():
    img, d = canvas()
    stars(d, 25)
    text_center(d, W/2, 110, "H4 · Memoria reconstructiva", 78, WHITE)
    # silueta de cabeza
    d.ellipse([250, 420, 550, 750], outline=WHITE, width=8)
    d.arc([250, 420, 550, 750], 180, 360, fill=WHITE, width=8)
    # cerebro brillante
    d.ellipse([330, 470, 470, 610], outline=AMBER, width=6)
    d.arc([330, 470, 470, 610], 200, 340, fill=CYAN, width=4)
    # camino punteado
    pts = [(640, 560), (760, 620), (880, 540), (1000, 660), (1120, 580), (1240, 640), (1360, 560)]
    for i in range(len(pts)-1):
        x1, y1 = pts[i]; x2, y2 = pts[i+1]
        steps = 12
        for k in range(steps):
            t = k/steps
            d.ellipse([x1+(x2-x1)*t-4, y1+(y2-y1)*t-4, x1+(x2-x1)*t+4, y1+(y2-y1)*t+4], fill=GREY)
    # formulario de reporte
    panel(d, 1300, 480, 470, 320, NAVY2, CYAN, 3)
    text_center(d, 1535, 540, "Formulario", 30, WHITE)
    d.rectangle([1350, 600, 1720, 640], outline=GREY, width=3)
    d.rectangle([1350, 660, 1720, 700], outline=GREY, width=3)
    text_center(d, 1535, 690, "demora = fecha reporte − fecha avistamiento", 22, GREY, maxw=430)
    text_center(d, W/2, 940, "Loftus (2005) · Kahneman & Tversky (1973)", 30, CYAN)
    accent_bar(d); bottom_bar(d)
    save(img, "escena8.png")

# ============ ESCENA 9 — DIAGRAMA DEL PROBLEMA ============
def escena9():
    img, d = canvas()
    stars(d, 20)
    text_center(d, W/2, 100, "Diagrama del problema", 80, WHITE)
    # nucleo central
    draw_eye(d, W/2, 480, 130, AMBER, 8)
    text_center(d, W/2, 450, "duración", 30, WHITE)
    text_center(d, W/2, 495, "VD", 34, AMBER)
    # anillo interno: elementos propios
    inner = [(W/2-380, 300, "forma"), (W/2+380, 300, "fecha"), (W/2-380, 700, "lugar"), (W/2+380, 700, "demora")]
    for x, y, lab in inner:
        draw_eye(d, x, y, 80, CYAN, 6)
        text_center(d, x, y, lab, 26, WHITE)
        d.line([W/2, 480, x, y], fill=GREY, width=4)
    text_center(d, W/2, 240, "Elementos propios", 30, CYAN)
    # anillo externo: contextuales
    outer = [("población", 150, 200), ("medios", 1770, 200), ("clima", 150, 780), ("cultura", 1770, 780), ("astronomía", W/2, 150), ("historia", W/2, 850)]
    for lab, x, y in outer:
        draw_eye(d, x, y, 72, GREY, 4)
        text_center(d, x, y, lab, 22, GREY)
    text_center(d, W/2, 950, "El contexto modula el reporte y la percepción", 30, WHITE, maxw=1200)
    accent_bar(d); bottom_bar(d)
    save(img, "escena9.png")

# ============ ESCENA 10 — COMPLEJIDAD ============
def escena10():
    img, d = canvas()
    stars(d, 20)
    text_center(d, W/2, 110, "Complejidad", 84, WHITE)
    # red de nodos con ciclo de retroalimentacion
    nodes = [(300, 400), (700, 300), (1100, 380), (1400, 550), (1100, 760), (700, 830), (330, 700)]
    for i in range(len(nodes)):
        x1, y1 = nodes[i]; x2, y2 = nodes[(i+1) % len(nodes)]
        d.line([x1, y1, x2, y2], fill=GREY, width=5)
    for i, (x, y) in enumerate(nodes):
        draw_eye(d, x, y, 55, AMBER if i % 2 == 0 else CYAN, 6)
    # flecha de bucle (retroalimentacion)
    d.arc([600, 180, 1500, 900], 20, 340, fill=AMBER, width=8)
    # ondas emergentes
    for k, (amp, cy) in enumerate([(30, 970), (45, 960)]):
        pts = []
        for x in range(0, W+1, 10):
            pts.append((x, cy + amp*math.sin(x/90 + k*2)))
        d.line(pts, fill=CYAN if k == 0 else WHITE, width=3)
    text_center(d, W/2, 1030, "emergencia · retroalimentación · no linealidad", 32, AMBER, maxw=1500)
    accent_bar(d); bottom_bar(d)
    save(img, "escena10.png")

# ============ ESCENA 11 — METODOLOGÍA ============
def escena11():
    img, d = canvas()
    stars(d, 15)
    text_center(d, W/2, 110, "Metodología", 84, WHITE)
    steps = [("1", "EDA", "limpieza y exploración"), ("2", "Hipótesis", "ANOVA · series temporales"),
             ("3", "Modelo", "multinivel log-lineal"), ("4", "Validación", "cruzada y residuos")]
    x0, y0, bw, bh = 170, 320, 380, 420
    for i, (num, t, sub) in enumerate(steps):
        x = x0 + i*(bw+70)
        panel(d, x, y0, bw, bh, NAVY2, CYAN if i % 2 == 0 else AMBER, 3)
        draw_eye(d, x+bw/2, y0+90, 55, AMBER if i % 2 == 0 else CYAN, 5)
        text_center(d, x+bw/2, y0+90, num, 40, WHITE)
        text_center(d, x+bw/2, y0+200, t, 40, WHITE, maxw=bw-40)
        text_center(d, x+bw/2, y0+280, sub, 24, GREY, maxw=bw-40)
        if i < 3:
            d.polygon([(x+bw+30, y0+bh/2-16), (x+bw+66, y0+bh/2), (x+bw+30, y0+bh/2+16)], fill=GREY)
    accent_bar(d); bottom_bar(d)
    save(img, "escena11.png")

# ============ ESCENA 12 — CIERRE ============
def escena12():
    img, d = canvas()
    stars(d, 90)
    draw_ship(d, 1500, 300, 60)
    # silueta de persona mirando
    d.ellipse([820, 760, 900, 840], fill=NAVY2)
    d.polygon([(780, 980), (940, 980), (920, 830), (800, 830)], fill=NAVY2)
    text_center(d, W/2, 130, "Gracias", 110, WHITE)
    text_center(d, W/2, 230, "Maestría en Analítica de Datos · Politécnico Grancolombiano", 36, CYAN, maxw=1600)
    text_center(d, W/2, 300, "Alejandro Quintero Ruiz · Pablo Stevens Casilimas", 30, GREY, maxw=1600)
    accent_bar(d); bottom_bar(d)
    save(img, "escena12.png")

if __name__ == "__main__":
    escena1(); escena2(); escena3(); escena4(); escena5(); escena6()
    escena7(); escena8(); escena9(); escena10(); escena11(); escena12()
    print("12 imagenes generadas")