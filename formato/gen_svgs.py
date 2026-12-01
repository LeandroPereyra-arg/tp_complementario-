"""Genera los diagramas SVG del TP de Ciclo de Vida del Software."""
import math
import os
import sys
from xml.sax.saxutils import escape

OUT = sys.argv[1]
os.makedirs(OUT, exist_ok=True)

FONT = "Segoe UI, Arial, Helvetica, sans-serif"
ST = {
    "fin": dict(fill="#d4edda", stroke="#2e7d32", tag="FINALIZADA", sw=2, dash=None),
    "act": dict(fill="#ffe0b2", stroke="#e65100", tag="ETAPA ACTUAL", sw=4, dash=None),
    "pen": dict(fill="#f1f3f5", stroke="#868e96", tag="PENDIENTE", sw=2, dash="7 5"),
}


def head(w, h, title):
    return [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" font-family="{FONT}">',
        "<defs>"
        '<marker id="arr" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="8" markerHeight="8" orient="auto-start-reverse">'
        '<path d="M0,0 L10,5 L0,10 z" fill="#444"/></marker>'
        '<marker id="arrG" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="8" markerHeight="8" orient="auto-start-reverse">'
        '<path d="M0,0 L10,5 L0,10 z" fill="#868e96"/></marker>'
        "</defs>",
        f'<rect width="{w}" height="{h}" fill="#ffffff"/>',
        f'<text x="{w/2}" y="30" text-anchor="middle" font-size="20" font-weight="700" fill="#212529">{escape(title)}</text>',
    ]


def text_lines(x, y, lines, size=14, weight="600", color="#212529", anchor="middle", lh=None):
    lh = lh or size * 1.25
    out = [f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-size="{size}" font-weight="{weight}" fill="{color}">']
    for i, ln in enumerate(lines):
        out.append(f'<tspan x="{x}" dy="{0 if i == 0 else lh}">{escape(ln)}</tspan>')
    out.append("</text>")
    return "".join(out)


def box(x, y, w, h, lines, state, tag=True, size=14):
    s = ST[state]
    dash = f' stroke-dasharray="{s["dash"]}"' if s["dash"] else ""
    out = [f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="9" fill="{s["fill"]}" stroke="{s["stroke"]}" stroke-width="{s["sw"]}"{dash}/>']
    lh = size * 1.22
    n = len(lines)
    block = n * lh + (14 if tag else 0)
    ty = y + (h - block) / 2 + size * 0.95
    out.append(text_lines(x + w / 2, ty, lines, size=size))
    if tag:
        out.append(f'<text x="{x + w/2}" y="{ty + (n - 1) * lh + 17}" text-anchor="middle" font-size="10.5" font-weight="700" letter-spacing="0.6" fill="{s["stroke"]}">{s["tag"]}</text>')
    return "".join(out)


def line(points, grey=False, dashed=False, width=2):
    d = "M" + " L".join(f"{px},{py}" for px, py in points)
    col, mk = ("#868e96", "arrG") if grey else ("#444", "arr")
    da = ' stroke-dasharray="6 4"' if dashed else ""
    return f'<path d="{d}" fill="none" stroke="{col}" stroke-width="{width}"{da} marker-end="url(#{mk})"/>'


def legend(x, y):
    out = []
    items = [("fin", "Etapa finalizada"), ("act", "Etapa actual"), ("pen", "Etapa pendiente")]
    for i, (k, label) in enumerate(items):
        s = ST[k]
        dash = f' stroke-dasharray="{s["dash"]}"' if s["dash"] else ""
        xx = x + i * 190
        out.append(f'<rect x="{xx}" y="{y}" width="30" height="18" rx="4" fill="{s["fill"]}" stroke="{s["stroke"]}" stroke-width="{min(s["sw"], 3)}"{dash}/>')
        out.append(f'<text x="{xx + 40}" y="{y + 14}" font-size="14" fill="#212529">{label}</text>')
    return "".join(out)


def save(name, parts):
    parts.append("</svg>")
    with open(os.path.join(OUT, name), "w", encoding="utf-8") as f:
        f.write("\n".join(parts))


# ---------------------------------------------------------------- 1. Cascada
W, H = 940, 600
p = head(W, H, "Situación 1 – Modelo en Cascada (Sistema de gestión veterinaria)")
etapas = [
    (["1. Planificación"], "fin"),
    (["2. Análisis de Requisitos"], "fin"),
    (["3. Diseño del Software"], "act"),
    (["4. Desarrollo o Programación"], "pen"),
    (["5. Pruebas"], "pen"),
    (["6. Implementación"], "pen"),
    (["7. Mantenimiento"], "pen"),
]
bw, bh, dy = 250, 56, 66
for i, (lines, st) in enumerate(etapas):
    x, y = 30 + i * 105, 55 + i * dy
    p.append(box(x, y, bw, bh, lines, st))
    if i < len(etapas) - 1:
        p.append(line([(x + bw, y + bh / 2), (x + bw + 40, y + bh / 2), (x + bw + 40, y + dy - 2)], grey=etapas[i + 1][1] == "pen"))
p.append(text_lines(40, 530, ["Cada etapa comienza cuando la anterior finaliza y es aprobada.",
                              "Requerimientos congelados  ·  Entrega única del sistema completo en 6 meses."],
                    size=13, weight="400", color="#495057", anchor="start"))
p.append(legend(40, 565))
save("situacion1_cascada.svg", p)

# ------------------------------------------------------------ 2. Incremental
cols = ["Análisis", "Diseño", "Programación", "Pruebas", ["Implementación", "(entrega)"]]
rows = [
    ("Incremento 1", "Registro de usuarios", ["fin"] * 5),
    ("Incremento 2", "Catálogo de productos", ["fin"] * 5),
    ("Incremento 3", "Carrito de compras", ["fin", "fin", "act", "pen", "pen"]),
    ("Incremento 4", "Pagos electrónicos", ["pen"] * 5),
    ("Incremento 5", "Seguimiento de pedidos", ["pen"] * 5),
    ("Incremento 6", "Reportes administrativos", ["pen"] * 5),
]
cw, ch, gap, stag, lx = 124, 50, 8, 34, 215
W = lx + stag * 5 + 5 * (cw + gap) + 30
H = 120 + len(rows) * (ch + 18) + 110
p = head(W, H, "Situación 2 – Modelo Incremental (Sistema de comercio electrónico)")
top = 70
for i, (inc, name, sts) in enumerate(rows):
    y = top + i * (ch + 18)
    p.append(text_lines(20, y + 21, [inc], size=14, weight="700", anchor="start"))
    p.append(text_lines(20, y + 40, [name], size=13, weight="400", color="#495057", anchor="start"))
    for j, st in enumerate(sts):
        x = lx + i * stag + j * (cw + gap)
        lab = cols[j] if isinstance(cols[j], list) else [cols[j]]
        p.append(box(x, y, cw, ch, lab, st, tag=st == "act", size=12.5 if len(lab) > 1 else 13.5))
        if j < 4:
            p.append(f'<path d="M{x + cw},{y + ch/2} L{x + cw + gap},{y + ch/2}" stroke="#adb5bd" stroke-width="2"/>')
yb = top + len(rows) * (ch + 18) + 10
p.append(line([(lx, yb), (W - 30, yb)], width=2))
p.append(text_lines(W - 30, yb + 20, ["Tiempo"], size=13, weight="600", color="#495057", anchor="end"))
p.append(text_lines(20, yb + 45, ["Incrementos 1 y 2 ya están en uso por los clientes. Cada incremento se integra al sistema existente."],
                    size=13, weight="400", color="#495057", anchor="start"))
p.append(legend(20, yb + 70))
save("situacion2_incremental.svg", p)

# ------------------------------------------------------------- 3. Prototipos
W, H = 1030, 420
p = head(W, H, "Situación 3 – Modelo de Construcción de Prototipos (App de transporte público)")
bw, bh, y0 = 175, 74, 70
xs = [20, 225, 430, 635]
top_row = [
    (["Recolección inicial", "de requisitos"], "fin"),
    (["Diseño rápido"], "fin"),
    (["Construcción", "del prototipo"], "fin"),
    (["Evaluación del", "prototipo por usuarios"], "act"),
]
for i, (lines, st) in enumerate(top_row):
    p.append(box(xs[i], y0, bw, bh, lines, st, size=13.5))
    if i < 3:
        p.append(line([(xs[i] + bw, y0 + bh / 2), (xs[i + 1] - 2, y0 + bh / 2)]))
# Refinamiento
ry = 235
p.append(box(635, ry, bw, bh, ["Refinamiento", "del prototipo"], "pen", size=13.5))
p.append(line([(635 + bw / 2, y0 + bh), (635 + bw / 2, ry - 2)], grey=True))
p.append(text_lines(635 + bw / 2 + 8, 180, ["No aprobado:", "cambios"], size=12, weight="400", color="#495057", anchor="start"))
p.append(line([(635, ry + bh / 2), (225 + bw / 2, ry + bh / 2), (225 + bw / 2, y0 + bh + 2)], grey=True, dashed=True))
p.append(text_lines(420, ry + bh / 2 - 8, ["Se repite el ciclo hasta que los usuarios aprueban"], size=12, weight="400", color="#495057"))
# Sistema definitivo
fx = 845
p.append(box(fx, y0 - 5, 170, 150, ["Desarrollo del", "sistema definitivo"], "pen", size=13.5))
p.append(text_lines(fx + 85, y0 + 112, ["diseño · programación", "pruebas · implementación", "mantenimiento"], size=10.5, weight="400", color="#495057", lh=13))
p.append(line([(635 + bw, y0 + bh / 2), (fx - 2, y0 + bh / 2)], grey=True))
p.append(text_lines(828, y0 + bh / 2 - 8, ["Sí"], size=12, weight="700", color="#495057"))
p.append(text_lines(20, 350, ["Prototipo desechable: simula la navegación entre pantallas, sin base de datos ni funcionalidades definitivas."],
                    size=13, weight="400", color="#495057", anchor="start"))
p.append(legend(20, 380))
save("situacion3_prototipos.svg", p)

# ---------------------------------------------------------------- 4. Espiral
W, H = 960, 800
p = head(W, H, "Situación 4 – Modelo en Espiral (Sistema de gestión hospitalaria)")
cx, cy = 480, 400
R = 300
p.append(f'<line x1="{cx - R - 20}" y1="{cy}" x2="{cx + R + 20}" y2="{cy}" stroke="#ced4da" stroke-width="1.5"/>')
p.append(f'<line x1="{cx}" y1="{cy - R}" x2="{cx}" y2="{cy + R}" stroke="#ced4da" stroke-width="1.5"/>')
# Cuadrantes (en sentido horario desde arriba a la izquierda)
quads = [
    ("1. Determinar objetivos,", "alternativas y restricciones", "(Planificación)", "fin", 20, 55, "start"),
    ("2. Evaluar alternativas,", "identificar y resolver riesgos", "(Análisis de riesgos)", "act", W - 20, 55, "end"),
    ("3. Desarrollar y validar", "la versión", "(Ingeniería)", "pen", W - 20, H - 165, "end"),
    ("4. Evaluación del cliente y", "planificación de la próxima", "vuelta", "pen", 20, H - 165, "start"),
]
for a, b, c, st, x, y, anc in quads:
    s = ST[st]
    rx = x if anc == "start" else x - 255
    dash = f' stroke-dasharray="{s["dash"]}"' if s["dash"] else ""
    p.append(f'<rect x="{rx}" y="{y}" width="255" height="88" rx="9" fill="{s["fill"]}" stroke="{s["stroke"]}" stroke-width="{s["sw"]}"{dash}/>')
    p.append(text_lines(rx + 127.5, y + 24, [a, b, c], size=13.5))
    p.append(f'<text x="{rx + 127.5}" y="{y + 82}" text-anchor="middle" font-size="10" font-weight="700" letter-spacing="0.6" fill="{s["stroke"]}">{"VUELTA 1: " + s["tag"]}</text>')

# Espiral de Arquímedes: 3 vueltas, 12 segmentos (uno por cuadrante)
r0, turns = 45, 3
k = (R - 30 - r0) / (turns * 360)


def pt(theta_deg):
    r = r0 + k * (theta_deg - 180)
    t = math.radians(theta_deg)
    return cx + r * math.cos(t), cy + r * math.sin(t)


for s_i in range(turns * 4):
    st = "fin" if s_i == 0 else "act" if s_i == 1 else "pen"
    a0 = 180 + s_i * 90
    pts = [pt(a0 + d) for d in range(0, 91, 3)]
    d = "M" + " L".join(f"{x:.1f},{y:.1f}" for x, y in pts)
    s = ST[st]
    width = 6 if st != "pen" else 3
    dash = ' stroke-dasharray="8 6"' if st == "pen" else ""
    end = ' marker-end="url(#arrG)"' if s_i == turns * 4 - 1 else ""
    p.append(f'<path d="{d}" fill="none" stroke="{s["stroke"]}" stroke-width="{width}"{dash} stroke-linecap="round"{end}/>')

# Marca "estamos aquí" en la mitad del segmento actual
mx, my = pt(180 + 90 + 45)
p.append(f'<circle cx="{mx:.1f}" cy="{my:.1f}" r="9" fill="#e65100" stroke="#fff" stroke-width="2"/>')
p.append(line([(mx + 120, my - 55), (mx + 13, my - 8)], width=2))
p.append(text_lines(mx + 125, my - 75, ["Estamos aquí:", "evaluando riesgos"], size=13, weight="700", color="#e65100", anchor="start"))
p.append(f'<circle cx="{cx}" cy="{cy}" r="5" fill="#2e7d32"/>')
p.append(text_lines(cx - 10, cy + 22, ["Inicio"], size=12, weight="600", color="#2e7d32", anchor="end"))
# Etiquetas de vueltas sobre el eje izquierdo
for t in range(turns):
    _, y = pt(270 + 360 * t)
    p.append(f'<text x="{cx - 6}" y="{y - 6:.1f}" text-anchor="end" font-size="12" font-weight="700" fill="#495057">Vuelta {t + 1}</text>')
p.append(text_lines(20, H - 40, ["Cada vuelta (V1, V2, V3…) produce una versión más completa del sistema, validada antes de avanzar."],
                    size=13, weight="400", color="#495057", anchor="start"))
p.append(legend(20, H - 25))
save("situacion4_espiral.svg", p)

# ----------------------------------------------------------------- 5. Scrum
W, H = 1090, 530
p = head(W, H, "Situación 5 – Modelo Ágil: Scrum (Sistema de gestión educativa)")
bw, bh, y0 = 150, 78, 105
xs = [20 + i * (bw + 27) for i in range(6)]
cyc = [
    (["Backlog del", "producto"], "fin"),
    (["Planificación", "del Sprint"], "fin"),
    (["Desarrollo", "del Sprint"], "act"),
    (["Revisión", "del Sprint"], "pen"),
    (["Retrospectiva", "del Sprint"], "pen"),
    (["Incremento", "entregado"], "pen"),
]
for i, (lines, st) in enumerate(cyc):
    p.append(box(xs[i], y0, bw, bh, lines, st, size=14))
    if i < 5:
        p.append(line([(xs[i] + bw, y0 + bh / 2), (xs[i + 1] - 2, y0 + bh / 2)], grey=cyc[i + 1][1] == "pen"))
# Daily scrum loop sobre el sprint
sx = xs[2] + bw / 2
p.append(f'<path d="M{sx - 30},{y0} C{sx - 45},{y0 - 45} {sx + 45},{y0 - 45} {sx + 30},{y0 + 1}" fill="none" stroke="#e65100" stroke-width="2.5" marker-end="url(#arr)"/>')
p.append(text_lines(sx, y0 - 42, ["Daily Scrum (cada 24 h)"], size=12, weight="700", color="#e65100"))
p.append(text_lines(sx, y0 + bh + 18, ["Sprint de 2 semanas"], size=12, weight="600", color="#495057"))
# Retorno al backlog
yr = y0 + bh + 50
p.append(line([(xs[5] + bw / 2, y0 + bh), (xs[5] + bw / 2, yr), (xs[0] + bw / 2, yr), (xs[0] + bw / 2, y0 + bh + 2)], grey=True, dashed=True))
p.append(text_lines((xs[0] + xs[5] + bw) / 2, yr - 8, ["Los directivos revisan, hacen observaciones y fijan nuevas prioridades para el próximo Sprint"], size=12, weight="400", color="#495057"))

# Línea de tiempo de módulos
mods = [("Autenticación", "fin"), ("Gestión de", "fin", "estudiantes"), ("Gestión de", "fin", "docentes"),
        ("Asistencias", "act"), ("Calificaciones", "pen"), ("Horarios", "pen"), ("Comunicaciones", "pen", "institucionales")]
mw, mh, mg, my0 = 136, 66, 14, 345
p.append(text_lines(20, my0 - 52, ["Avance del Backlog del producto (módulos)"], size=15, weight="700", anchor="start"))
for i, m in enumerate(mods):
    x = 20 + i * (mw + mg)
    lines = [m[0]] + ([m[2]] if len(m) > 2 else [])
    p.append(box(x, my0, mw, mh, lines, m[1], size=13))
groups = [(0, 2, "Incrementos ya entregados", "#2e7d32"), (3, 3, "Sprint actual", "#e65100"), (4, 6, "Próximos Sprints", "#868e96")]
for a, b, label, col in groups:
    x1 = 20 + a * (mw + mg)
    x2 = 20 + b * (mw + mg) + mw
    yy = my0 - 12
    p.append(f'<path d="M{x1},{yy + 6} L{x1},{yy} L{x2},{yy} L{x2},{yy + 6}" fill="none" stroke="{col}" stroke-width="2"/>')
    p.append(text_lines((x1 + x2) / 2, yy - 6, [label], size=12.5, weight="700", color=col))
p.append(text_lines(20, my0 + mh + 30, ["El orden de los próximos Sprints puede cambiar según las prioridades que establezcan los directivos."],
                    size=13, weight="400", color="#495057", anchor="start"))
p.append(legend(20, my0 + mh + 55))
save("situacion5_scrum.svg", p)
print("ok")
