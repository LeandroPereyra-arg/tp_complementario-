"""Genera un archivo .drawio (diagrams.net) con los 5 diagramas editables, una pestaña por situación."""
import math
import sys
from xml.sax.saxutils import escape, quoteattr

OUT = sys.argv[1]

ST = {
    "fin": ("#d4edda", "#2e7d32", "FINALIZADA", "strokeWidth=2;"),
    "act": ("#ffe0b2", "#e65100", "ETAPA ACTUAL", "strokeWidth=4;"),
    "pen": ("#f1f3f5", "#868e96", "PENDIENTE", "strokeWidth=2;dashed=1;dashPattern=6 4;"),
}
FONT = "fontFamily=Helvetica;"


class Page:
    def __init__(self, name, w, h):
        self.name, self.w, self.h = name, w, h
        self.cells = []
        self.n = 1
        self.pfx = f"s{len(pages) + 1}"

    def _id(self):
        self.n += 1
        return f"{self.pfx}-c{self.n}"

    def add(self, xml):
        self.cells.append(xml)

    def vertex(self, x, y, w, h, value, style):
        i = self._id()
        self.add(f'<mxCell id="{i}" value={quoteattr(value)} style={quoteattr(style)} vertex="1" parent="{self.pfx}-1">'
                 f'<mxGeometry x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" as="geometry"/></mxCell>')
        return i

    def box(self, x, y, w, h, lines, state, tag=True, size=13, sub=None):
        fill, stroke, label, extra = ST[state]
        val = "<br>".join(escape(l) for l in lines)
        if tag:
            val += f'<br><font style="font-size:10px" color="{stroke}">{label}</font>'
        if sub:
            val += f'<br><br><span style="font-weight:normal;font-size:10px;color:#495057">{"<br>".join(escape(x) for x in sub)}</span>'
        style = (f"rounded=1;arcSize=14;whiteSpace=wrap;html=1;fillColor={fill};strokeColor={stroke};{extra}"
                 f"fontStyle=1;fontSize={size};fontColor=#212529;{FONT}")
        return self.vertex(x, y, w, h, val, style)

    def text(self, x, y, w, h, txt, size=12, color="#495057", bold=False, align="left"):
        style = (f"text;strokeColor=none;fillColor=none;html=1;whiteSpace=wrap;align={align};verticalAlign=middle;fontSize={size};"
                 f"fontColor={color};fontStyle={1 if bold else 0};{FONT}")
        return self.vertex(x, y, w, h, escape(txt).replace("\n", "<br>"), style)

    def edge(self, src, tgt, grey=False, dashed=False, extra="", label="", points=None):
        i = self._id()
        col = "#868e96" if grey else "#444444"
        style = (f"edgeStyle=orthogonalEdgeStyle;rounded=0;html=1;endArrow=block;endFill=1;strokeColor={col};"
                 f"strokeWidth=2;fontSize=11;fontColor=#495057;labelBackgroundColor=#ffffff;{'dashed=1;' if dashed else ''}{extra}")
        pts = ""
        if points:
            pts = '<Array as="points">' + "".join(f'<mxPoint x="{px:.1f}" y="{py:.1f}"/>' for px, py in points) + "</Array>"
        self.add(f'<mxCell id="{i}" value={quoteattr(label)} style={quoteattr(style)} edge="1" parent="{self.pfx}-1" source="{src}" target="{tgt}">'
                 f'<mxGeometry relative="1" as="geometry">{pts}</mxGeometry></mxCell>')

    def free_edge(self, pts, style):
        i = self._id()
        (sx, sy), (tx, ty), mid = pts[0], pts[-1], pts[1:-1]
        arr = '<Array as="points">' + "".join(f'<mxPoint x="{px:.1f}" y="{py:.1f}"/>' for px, py in mid) + "</Array>" if mid else ""
        self.add(f'<mxCell id="{i}" value="" style={quoteattr(style)} edge="1" parent="{self.pfx}-1">'
                 f'<mxGeometry relative="1" as="geometry"><mxPoint x="{sx:.1f}" y="{sy:.1f}" as="sourcePoint"/>'
                 f'<mxPoint x="{tx:.1f}" y="{ty:.1f}" as="targetPoint"/>{arr}</mxGeometry></mxCell>')

    def title(self, txt):
        self.text(0, 10, self.w, 30, txt, size=20, color="#212529", bold=True, align="center")

    def legend(self, x, y):
        for k, (st, label) in enumerate([("fin", "Etapa finalizada"), ("act", "Etapa actual"), ("pen", "Etapa pendiente")]):
            fill, stroke, _, extra = ST[st]
            self.vertex(x + k * 190, y, 30, 18, "", f"rounded=1;html=1;fillColor={fill};strokeColor={stroke};{extra.replace('strokeWidth=4', 'strokeWidth=3')}")
            self.text(x + k * 190 + 38, y - 3, 140, 24, label, size=13, color="#212529")

    def xml(self, idx):
        body = "".join(self.cells)
        return (f'<diagram id="p{idx}" name={quoteattr(self.name)}><mxGraphModel dx="1200" dy="800" grid="1" gridSize="10" '
                f'guides="1" tooltips="1" connect="1" arrows="1" fold="1" page="1" pageScale="1" pageWidth="{self.w}" '
                f'pageHeight="{self.h}" background="#ffffff" math="0" shadow="0"><root><mxCell id="{self.pfx}-0"/><mxCell id="{self.pfx}-1" parent="{self.pfx}-0"/>'
                f"{body}</root></mxGraphModel></diagram>")


pages = []

# ---------------------------------------------------------------- 1. Cascada
p = Page("Situación 1 - Cascada", 940, 600)
p.title("Situación 1 – Modelo en Cascada (Sistema de gestión veterinaria)")
etapas = [("1. Planificación", "fin"), ("2. Análisis de Requisitos", "fin"), ("3. Diseño del Software", "act"),
          ("4. Desarrollo o Programación", "pen"), ("5. Pruebas", "pen"), ("6. Implementación", "pen"), ("7. Mantenimiento", "pen")]
ids = []
for i, (t, st) in enumerate(etapas):
    ids.append(p.box(30 + i * 105, 55 + i * 66, 250, 56, [t], st))
for i in range(len(ids) - 1):
    p.edge(ids[i], ids[i + 1], grey=etapas[i + 1][1] == "pen", extra="exitX=1;exitY=0.5;entryX=0.66;entryY=0;")
p.text(40, 515, 700, 36, "Cada etapa comienza cuando la anterior finaliza y es aprobada.\nRequerimientos congelados · Entrega única del sistema completo en 6 meses.", size=13)
p.legend(40, 565)
pages.append(p)

# ------------------------------------------------------------ 2. Incremental
cols = [["Análisis"], ["Diseño"], ["Programación"], ["Pruebas"], ["Implementación", "(entrega)"]]
rows = [("Incremento 1", "Registro de usuarios", ["fin"] * 5), ("Incremento 2", "Catálogo de productos", ["fin"] * 5),
        ("Incremento 3", "Carrito de compras", ["fin", "fin", "act", "pen", "pen"]), ("Incremento 4", "Pagos electrónicos", ["pen"] * 5),
        ("Incremento 5", "Seguimiento de pedidos", ["pen"] * 5), ("Incremento 6", "Reportes administrativos", ["pen"] * 5)]
cw, ch, gap, stag, lx = 124, 50, 8, 34, 215
W = lx + stag * 5 + 5 * (cw + gap) + 30
p = Page("Situación 2 - Incremental", W, 640)
p.title("Situación 2 – Modelo Incremental (Sistema de comercio electrónico)")
for i, (inc, name, sts) in enumerate(rows):
    y = 70 + i * (ch + 18)
    p.text(20, y + 2, 190, 22, inc, size=14, color="#212529", bold=True)
    p.text(20, y + 24, 190, 22, name, size=13)
    prev = None
    for j, st in enumerate(sts):
        x = lx + i * stag + j * (cw + gap)
        c = p.box(x, y, cw, ch, cols[j], st, tag=st == "act", size=12)
        if prev:
            p.edge(prev, c, grey=True, extra="endArrow=none;exitX=1;exitY=0.5;entryX=0;entryY=0.5;strokeWidth=1.5;")
        prev = c
yb = 70 + len(rows) * (ch + 18) + 10
p.free_edge([(lx, yb), (W - 30, yb)], "endArrow=block;endFill=1;html=1;strokeColor=#444444;strokeWidth=2;")
p.text(W - 130, yb + 6, 100, 20, "Tiempo", size=13, bold=True, align="right")
p.text(20, yb + 30, 800, 24, "Incrementos 1 y 2 ya están en uso por los clientes. Cada incremento se integra al sistema existente.", size=13)
p.legend(20, yb + 70)
pages.append(p)

# ------------------------------------------------------------- 3. Prototipos
p = Page("Situación 3 - Prototipos", 1030, 420)
p.title("Situación 3 – Modelo de Construcción de Prototipos (App de transporte público)")
bw, bh, y0 = 175, 74, 70
xs = [20, 225, 430, 635]
top = [(["Recolección inicial", "de requisitos"], "fin"), (["Diseño rápido"], "fin"),
       (["Construcción", "del prototipo"], "fin"), (["Evaluación del", "prototipo por usuarios"], "act")]
tid = [p.box(xs[i], y0, bw, bh, l, s) for i, (l, s) in enumerate(top)]
for i in range(3):
    p.edge(tid[i], tid[i + 1], extra="exitX=1;exitY=0.5;entryX=0;entryY=0.5;")
ref = p.box(635, 235, bw, bh, ["Refinamiento", "del prototipo"], "pen")
p.edge(tid[3], ref, grey=True, label="No aprobado: cambios", extra="exitX=0.5;exitY=1;entryX=0.5;entryY=0;")
p.edge(ref, tid[1], grey=True, dashed=True, label="Se repite el ciclo hasta que los usuarios aprueban",
       extra="exitX=0;exitY=0.5;entryX=0.5;entryY=1;")
fin = p.box(845, 65, 170, 150, ["Desarrollo del", "sistema definitivo"], "pen",
           sub=["diseño · programación", "pruebas · implementación", "mantenimiento"])
p.edge(tid[3], fin, grey=True, label="Sí", extra="exitX=1;exitY=0.5;entryX=0;entryY=0.33;")
p.text(20, 340, 900, 22, "Prototipo desechable: simula la navegación entre pantallas, sin base de datos ni funcionalidades definitivas.", size=13)
p.legend(20, 380)
pages.append(p)

# ---------------------------------------------------------------- 4. Espiral
W, H = 960, 800
p = Page("Situación 4 - Espiral", W, H)
p.title("Situación 4 – Modelo en Espiral (Sistema de gestión hospitalaria)")
cx, cy, R = 480, 400, 300
p.free_edge([(cx - R - 20, cy), (cx + R + 20, cy)], "endArrow=none;html=1;strokeColor=#ced4da;strokeWidth=1.5;")
p.free_edge([(cx, cy - R), (cx, cy + R)], "endArrow=none;html=1;strokeColor=#ced4da;strokeWidth=1.5;")
quads = [("1. Determinar objetivos, alternativas y restricciones (Planificación)", "fin", 20, 55),
         ("2. Evaluar alternativas, identificar y resolver riesgos (Análisis de riesgos)", "act", W - 275, 55),
         ("3. Desarrollar y validar la versión (Ingeniería)", "pen", W - 275, H - 165),
         ("4. Evaluación del cliente y planificación de la próxima vuelta", "pen", 20, H - 165)]
for txt, st, x, y in quads:
    fill, stroke, label, extra = ST[st]
    p.vertex(x, y, 255, 88, f'{escape(txt)}<br><font style="font-size:10px" color="{stroke}">VUELTA 1: {label}</font>',
             f"rounded=1;whiteSpace=wrap;html=1;fillColor={fill};strokeColor={stroke};{extra}fontStyle=1;fontSize=13;fontColor=#212529;{FONT}")
r0, turns = 45, 3
k = (R - 30 - r0) / (turns * 360)


def pt(d):
    r = r0 + k * (d - 180)
    t = math.radians(d)
    return cx + r * math.cos(t), cy + r * math.sin(t)


for s in range(turns * 4):
    st = "fin" if s == 0 else "act" if s == 1 else "pen"
    a0 = 180 + s * 90
    pts = [pt(a0 + d) for d in range(0, 91, 10)]
    stroke = ST[st][1]
    w = 6 if st != "pen" else 3
    style = (f"curved=1;html=1;strokeColor={stroke};strokeWidth={w};"
             f"{'dashed=1;dashPattern=8 6;' if st == 'pen' else ''}"
             f"endArrow={'block;endFill=1' if s == turns * 4 - 1 else 'none'};")
    p.free_edge(pts, style)
mx, my = pt(315)
p.vertex(mx - 9, my - 9, 18, 18, "", "shape=ellipse;perimeter=ellipsePerimeter;html=1;fillColor=#e65100;strokeColor=#ffffff;strokeWidth=2;")
p.text(mx + 115, my - 95, 160, 40, "Estamos aquí:\nevaluando riesgos", size=13, color="#e65100", bold=True)
p.free_edge([(mx + 120, my - 55), (mx + 13, my - 8)], "endArrow=block;endFill=1;html=1;strokeColor=#444444;strokeWidth=2;")
p.vertex(cx - 5, cy - 5, 10, 10, "", "shape=ellipse;perimeter=ellipsePerimeter;html=1;fillColor=#2e7d32;strokeColor=none;")
p.text(cx - 60, cy + 10, 50, 20, "Inicio", size=12, color="#2e7d32", bold=True, align="right")
for t in range(turns):
    _, y = pt(270 + 360 * t)
    p.text(cx - 80, y - 22, 74, 18, f"Vuelta {t + 1}", size=12, bold=True, align="right")
p.text(20, H - 55, 900, 22, "Cada vuelta (V1, V2, V3…) produce una versión más completa del sistema, validada antes de avanzar.", size=13)
p.legend(20, H - 25)
pages.append(p)

# ----------------------------------------------------------------- 5. Scrum
p = Page("Situación 5 - Ágil (Scrum)", 1090, 530)
p.title("Situación 5 – Modelo Ágil: Scrum (Sistema de gestión educativa)")
bw, bh, y0 = 150, 78, 105
xs = [20 + i * (bw + 27) for i in range(6)]
cyc = [(["Backlog del", "producto"], "fin"), (["Planificación", "del Sprint"], "fin"), (["Desarrollo", "del Sprint"], "act"),
       (["Revisión", "del Sprint"], "pen"), (["Retrospectiva", "del Sprint"], "pen"), (["Incremento", "entregado"], "pen")]
cid = [p.box(xs[i], y0, bw, bh, l, s, size=14) for i, (l, s) in enumerate(cyc)]
for i in range(5):
    p.edge(cid[i], cid[i + 1], grey=cyc[i + 1][1] == "pen", extra="exitX=1;exitY=0.5;entryX=0;entryY=0.5;")
p.edge(cid[2], cid[2], extra="exitX=0.3;exitY=0;entryX=0.7;entryY=0;strokeColor=#e65100;", points=[(xs[2] + 45, y0 - 35), (xs[2] + 105, y0 - 35)])
p.text(xs[2] - 20, y0 - 62, bw + 40, 20, "Daily Scrum (cada 24 h)", size=12, color="#e65100", bold=True, align="center")
p.text(xs[2], y0 + bh + 6, bw, 20, "Sprint de 2 semanas", size=12, bold=True, align="center")
p.edge(cid[5], cid[0], grey=True, dashed=True, label="Los directivos revisan, hacen observaciones y fijan nuevas prioridades para el próximo Sprint",
       extra="exitX=0.5;exitY=1;entryX=0.5;entryY=1;", points=[(xs[5] + bw / 2, y0 + bh + 50), (xs[0] + bw / 2, y0 + bh + 50)])
mods = [("Autenticación", "fin"), ("Gestión de estudiantes", "fin"), ("Gestión de docentes", "fin"), ("Asistencias", "act"),
        ("Calificaciones", "pen"), ("Horarios", "pen"), ("Comunicaciones institucionales", "pen")]
mw, mh, mg, my0 = 136, 66, 14, 345
p.text(20, my0 - 62, 500, 22, "Avance del Backlog del producto (módulos)", size=15, color="#212529", bold=True)
for i, (m, st) in enumerate(mods):
    p.box(20 + i * (mw + mg), my0, mw, mh, [m], st)
for a, b, label, col in [(0, 2, "Incrementos ya entregados", "#2e7d32"), (3, 3, "Sprint actual", "#e65100"), (4, 6, "Próximos Sprints", "#868e96")]:
    x1, x2 = 20 + a * (mw + mg), 20 + b * (mw + mg) + mw
    p.free_edge([(x1, my0 - 6), (x1, my0 - 12), (x2, my0 - 12), (x2, my0 - 6)], f"endArrow=none;html=1;rounded=0;strokeColor={col};strokeWidth=2;")
    p.text(x1, my0 - 36, x2 - x1, 20, label, size=12.5, color=col, bold=True, align="center")
p.text(20, my0 + mh + 18, 900, 22, "El orden de los próximos Sprints puede cambiar según las prioridades que establezcan los directivos.", size=13)
p.legend(20, my0 + mh + 55)
pages.append(p)

xml = '<mxfile host="app.diagrams.net" agent="TP Ciclo de Vida" version="24.7.17">' + "".join(pg.xml(i) for i, pg in enumerate(pages)) + "</mxfile>"
with open(OUT, "w", encoding="utf-8") as f:
    f.write(xml)
print("ok", len(pages), "páginas")
