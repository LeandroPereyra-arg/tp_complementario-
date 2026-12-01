// Genera el TP en Word con el formato pedido por la cátedra.
// Uso: node build_docx.js <md> <assets> <salida.docx> [pages.json]
const fs = require("fs");
const path = require("path");
const {
  Document, Packer, Paragraph, TextRun, ImageRun, Table, TableRow, TableCell, Header, Footer,
  AlignmentType, HeadingLevel, LevelFormat, WidthType, ShadingType, BorderStyle, PageNumber,
  TabStopType, HorizontalPositionRelativeFrom, VerticalPositionRelativeFrom, HorizontalPositionAlign,
  VerticalPositionAlign, TextWrappingType, PositionalTab, PositionalTabAlignment, PositionalTabRelativeTo,
  PositionalTabLeader, VerticalAlign, TableLayoutType, LineRuleType,
} = require("docx");

const [mdPath, assets, outPath, pagesPath] = process.argv.slice(2);
const pages = pagesPath && fs.existsSync(pagesPath) ? JSON.parse(fs.readFileSync(pagesPath, "utf8")) : {};
const md = fs.readFileSync(mdPath, "utf8").split("\n");

const FONT = "Arial";
const MAROON = "6D1B2A";
const CM = 567; // DXA por cm
const BODY = 22; // 11 pt
const TITLE = 24; // 12 pt
const CONTENT_W = 11906 - 2 * Math.round(2.5 * CM); // ancho útil A4 con márgenes de 2,5 cm

// ---------------------------------------------------------------- texto inline
function runs(text, base = {}) {
  const out = [];
  const re = /(\*\*[^*]+\*\*|\*[^*]+\*|\[[^\]]+\]\([^)]+\))/g;
  let last = 0, m;
  while ((m = re.exec(text))) {
    if (m.index > last) out.push(new TextRun({ text: text.slice(last, m.index), ...base }));
    const t = m[0];
    if (t.startsWith("**")) out.push(new TextRun({ text: t.slice(2, -2), bold: true, ...base }));
    else if (t.startsWith("*")) out.push(new TextRun({ text: t.slice(1, -1), italics: true, ...base }));
    else out.push(new TextRun({ text: t.replace(/^\[([^\]]+)\].*$/, "$1"), ...base }));
    last = m.index + t.length;
  }
  if (last < text.length) out.push(new TextRun({ text: text.slice(last), ...base }));
  return out;
}

const body = (text, opts = {}) => new Paragraph({ children: runs(text), alignment: AlignmentType.JUSTIFIED, ...opts });

// ---------------------------------------------------------------- tablas
const border = { style: BorderStyle.SINGLE, size: 4, color: "BFBFBF" };
const borders = { top: border, bottom: border, left: border, right: border };

function colWidths(n, header) {
  const h = header.map((c) => c.toLowerCase());
  let pct;
  if (n === 2 && h[0] === "ventajas") pct = [50, 50];
  else if (n === 2) pct = [31, 69];
  else if (n === 5) pct = [7, 17, 19, 24, 33];
  else if (n === 3) pct = [27, 61, 12];
  else pct = Array(n).fill(100 / n);
  const w = pct.map((p) => Math.floor((CONTENT_W * p) / 100));
  w[w.length - 1] += CONTENT_W - w.reduce((a, b) => a + b, 0);
  return w;
}

function table(rows) {
  const cells = rows.map((r) => r.replace(/^\||\|$/g, "").split("|").map((c) => c.trim()));
  const header = cells[0].map((c) => (c === "Situación" ? "N.º" : c === "Modelo seleccionado" ? "Modelo" : c));
  const data = cells.slice(2);
  const widths = colWidths(header.length, header);
  const mkRow = (r, isHead) =>
    new TableRow({
      tableHeader: isHead,
      cantSplit: true,
      children: r.map((c, i) =>
        new TableCell({
          width: { size: widths[i], type: WidthType.DXA },
          borders,
          verticalAlign: isHead ? VerticalAlign.CENTER : VerticalAlign.TOP,
          shading: isHead ? { fill: "F2E6E8", type: ShadingType.CLEAR, color: "auto" } : undefined,
          margins: { top: 70, bottom: 70, left: 110, right: 110 },
          children: [
            new Paragraph({
              spacing: { line: 276, before: 0, after: 0 },
              children: isHead ? runs(c, { bold: true, color: MAROON }) : runs(c),
            }),
          ],
        })
      ),
    });
  return new Table({
    width: { size: CONTENT_W, type: WidthType.DXA },
    columnWidths: widths,
    layout: TableLayoutType.FIXED,
    rows: [mkRow(header, true), ...data.map((r) => mkRow(r, false))],
  });
}

// ---------------------------------------------------------------- imágenes
let fig = 0;
const PNG_SIZE = (f) => {
  const b = fs.readFileSync(f);
  return { w: b.readUInt32BE(16), h: b.readUInt32BE(20), data: b };
};
function figure(alt, file) {
  fig++;
  const png = path.join(assets, path.basename(file).replace(".svg", ".png"));
  const { w, h, data } = PNG_SIZE(png);
  let width = 600; // px a 96 ppp ≈ 15,9 cm (ancho útil 16 cm)
  let height = Math.round((width * h) / w);
  if (height > 520) { height = 520; width = Math.round((520 * w) / h); }
  return [
    new Paragraph({
      alignment: AlignmentType.CENTER,
      keepNext: true,
      spacing: { before: 120, after: 60, line: 240, lineRule: LineRuleType.AUTO },
      children: [new ImageRun({ type: "png", data, transformation: { width, height }, altText: { title: alt, description: alt, name: `figura${fig}` } })],
    }),
    new Paragraph({
      alignment: AlignmentType.CENTER,
      children: [new TextRun({ text: `Figura ${fig}. `, bold: true, italics: true }), new TextRun({ text: alt.replace(":", " –") + ".", italics: true })],
    }),
  ];
}

// ---------------------------------------------------------------- contenido del md
const start = md.findIndex((l) => l.trim() === "---");
const content = [];
const headings1 = [];
let i = start + 1;
while (i < md.length) {
  const line = md[i];
  const t = line.trim();
  if (!t || t === "---") { i++; continue; }
  if (t.startsWith("## ")) {
    const txt = t.slice(3);
    headings1.push(txt);
    content.push(new Paragraph({ heading: HeadingLevel.HEADING_1, pageBreakBefore: true, children: [new TextRun(txt)] }));
  } else if (t.startsWith("### ")) {
    content.push(new Paragraph({ heading: HeadingLevel.HEADING_2, children: [new TextRun(t.slice(4))] }));
  } else if (t.startsWith("|")) {
    const rows = [];
    while (i < md.length && md[i].trim().startsWith("|")) rows.push(md[i++].trim());
    content.push(table(rows));
    content.push(new Paragraph({ spacing: { after: 0, line: 240 }, children: [] }));
    continue;
  } else if (t.startsWith("- ")) {
    content.push(body(t.slice(2), { numbering: { reference: "bullets", level: 0 } }));
  } else if (t.startsWith("![")) {
    const m = t.match(/^!\[([^\]]*)\]\(([^)]+)\)/);
    content.push(...figure(m[1], m[2]));
  } else {
    content.push(body(t));
  }
  i++;
}

// ---------------------------------------------------------------- portada
const logo = fs.readFileSync(path.join(assets, "logo.png"));
const watermark = fs.readFileSync(path.join(assets, "watermark.png"));
const noBorder = { style: BorderStyle.NONE, size: 0, color: "FFFFFF" };
const line = { style: BorderStyle.SINGLE, size: 4, color: "D9C2C6" };
const dataRow = (k, v) =>
  new TableRow({
    children: [
      [k, 2600, true],
      [v, 4200, false],
    ].map(([txt, w, b]) =>
      new TableCell({
        width: { size: w, type: WidthType.DXA },
        borders: { top: noBorder, left: noBorder, right: noBorder, bottom: line },
        margins: { top: 90, bottom: 90, left: 80, right: 80 },
        children: [new Paragraph({ children: [new TextRun({ text: txt, bold: b, color: b ? MAROON : "262626" })] })],
      })
    ),
  });

const cover = [
  new Paragraph({ alignment: AlignmentType.CENTER, spacing: { before: 400, after: 300, line: 240, lineRule: LineRuleType.AUTO }, children: [new ImageRun({ type: "png", data: logo, transformation: { width: 245, height: 245 }, altText: { title: "Logo", description: "Escudo de la E.E.S. Técnica N.º 1 Esteban Echeverría", name: "logo" } })] }),
  new Paragraph({ alignment: AlignmentType.CENTER, spacing: { after: 0 }, children: [new TextRun({ text: "E.E.S. TÉCNICA N.º 1 “ESTEBAN ECHEVERRÍA”", bold: true, color: "404040" })] }),
  new Paragraph({ alignment: AlignmentType.CENTER, spacing: { after: 600 }, children: [new TextRun({ text: "Técnico en Programación", color: "595959" })] }),
  new Paragraph({ alignment: AlignmentType.CENTER, spacing: { after: 60 }, border: { top: { style: BorderStyle.SINGLE, size: 12, color: MAROON, space: 10 } }, children: [new TextRun({ text: "TRABAJO PRÁCTICO COMPLEMENTARIO", bold: true, size: TITLE, color: MAROON })] }),
  new Paragraph({ alignment: AlignmentType.CENTER, spacing: { after: 700 }, border: { bottom: { style: BorderStyle.SINGLE, size: 12, color: MAROON, space: 10 } }, children: [new TextRun({ text: "Modelos de Ciclo de Vida del Software", bold: true, size: TITLE })] }),
  new Table({
    width: { size: 6800, type: WidthType.DXA },
    columnWidths: [2600, 4200],
    alignment: AlignmentType.CENTER,
    rows: [
      dataRow("Materia", "Modelos y Sistemas II"),
      dataRow("Docente", "Gareis Pablo"),
      dataRow("Curso", "7°3"),
      dataRow("Alumno", "Leandro Enrique Pereyra"),
      dataRow("Fecha de entrega", "3 de diciembre de 2026"),
    ],
  }),
];

// ---------------------------------------------------------------- índice
const indexEntries = ["Introducción", ...headings1];
const toc = [
  new Paragraph({ heading: HeadingLevel.HEADING_1, pageBreakBefore: true, children: [new TextRun("Índice")] }),
  ...indexEntries.map((h) =>
    new Paragraph({
      spacing: { line: 360, after: 60 },
      tabStops: [{ type: TabStopType.RIGHT, position: CONTENT_W, leader: "dot" }],
      children: [new TextRun({ text: h }), new TextRun({ text: "\t" + String(pages[h] || "0") })],
    })
  ),
];

const intro = [
  new Paragraph({ heading: HeadingLevel.HEADING_1, pageBreakBefore: true, children: [new TextRun("Introducción")] }),
  body("El presente trabajo analiza cinco situaciones problemáticas correspondientes a distintos sistemas informáticos. Para cada una se selecciona el modelo de Ciclo de Vida del Software más adecuado, se justifica la elección, se identifica la etapa en la que se encuentra el proyecto, se describen las etapas desarrolladas y pendientes, se mencionan las ventajas y desventajas del modelo y se incluye su representación gráfica."),
  body("El análisis toma como base el material de la cátedra, en especial la Clase N.º 1 (El Ciclo de Vida del Software): sus etapas (Planificación, Análisis de Requisitos, Diseño del Software, Desarrollo o Programación, Pruebas, Implementación y Mantenimiento), los tipos de mantenimiento y las características, ventajas y desventajas de cada modelo. Antes de las situaciones se incluye un marco teórico que resume esos conceptos."),
  body("Al final del documento se presenta un cuadro comparativo que resume el modelo elegido, la etapa actual y el factor decisivo de cada situación."),
  new Paragraph({ heading: HeadingLevel.HEADING_2, children: [new TextRun("Referencias de los gráficos")] }),
  body("En todas las representaciones gráficas se utiliza el mismo código de colores:"),
  ...[
    ["Verde: ", "etapa finalizada.", "2E7D32"],
    ["Naranja: ", "etapa actual.", "E65100"],
    ["Gris punteado: ", "etapa pendiente.", "6C757D"],
  ].map(([a, b, c]) => new Paragraph({ alignment: AlignmentType.JUSTIFIED, numbering: { reference: "bullets", level: 0 }, children: [new TextRun({ text: a, bold: true, color: c }), new TextRun(b)] })),
];

// ---------------------------------------------------------------- encabezado y pie
const small = { size: 18, color: "7F7F7F" };
const header = new Header({
  children: [
    new Paragraph({
      border: { bottom: { style: BorderStyle.SINGLE, size: 4, color: "D9C2C6", space: 4 } },
      tabStops: [{ type: TabStopType.RIGHT, position: CONTENT_W }],
      children: [
        new ImageRun({
          type: "png",
          data: watermark,
          transformation: { width: 520, height: 520 },
          altText: { title: "Marca de agua", description: "Marca de agua con el escudo de la escuela", name: "marca-de-agua" },
          floating: {
            horizontalPosition: { relative: HorizontalPositionRelativeFrom.PAGE, align: HorizontalPositionAlign.CENTER },
            verticalPosition: { relative: VerticalPositionRelativeFrom.PAGE, align: VerticalPositionAlign.CENTER },
            behindDocument: true,
            allowOverlap: true,
            wrap: { type: TextWrappingType.NONE },
          },
        }),
        new TextRun({ text: "E.E.S. Técnica N.º 1 “Esteban Echeverría”", ...small }),
        new TextRun({ text: "\tModelos y Sistemas II · TP Complementario", ...small }),
      ],
    }),
  ],
});
const footer = new Footer({
  children: [
    new Paragraph({
      border: { top: { style: BorderStyle.SINGLE, size: 4, color: "D9C2C6", space: 4 } },
      tabStops: [{ type: TabStopType.RIGHT, position: CONTENT_W }],
      children: [
        new TextRun({ text: "Leandro Enrique Pereyra · 7°3", ...small }),
        new TextRun({ children: ["\tPágina ", PageNumber.CURRENT, " de ", PageNumber.TOTAL_PAGES], ...small }),
      ],
    }),
  ],
});
const empty = () => new Paragraph({ children: [] });

// ---------------------------------------------------------------- documento
const doc = new Document({
  creator: "Leandro Enrique Pereyra",
  title: "TP Complementario – Modelos de Ciclo de Vida del Software",
  styles: {
    default: { document: { run: { font: FONT, size: BODY }, paragraph: { spacing: { line: 360, lineRule: LineRuleType.AUTO, after: 120 } } } },
    paragraphStyles: [
      { id: "Heading1", name: "Heading 1", basedOn: "Normal", next: "Normal", quickFormat: true,
        run: { font: FONT, size: TITLE, bold: true, color: MAROON },
        paragraph: { spacing: { before: 0, after: 240, line: 360 }, keepNext: true, outlineLevel: 0,
          border: { bottom: { style: BorderStyle.SINGLE, size: 8, color: MAROON, space: 4 } } } },
      { id: "Heading2", name: "Heading 2", basedOn: "Normal", next: "Normal", quickFormat: true,
        run: { font: FONT, size: BODY, bold: true, color: "262626" },
        paragraph: { spacing: { before: 240, after: 80, line: 360 }, keepNext: true, outlineLevel: 1 } },
    ],
  },
  numbering: {
    config: [{ reference: "bullets", levels: [{ level: 0, format: LevelFormat.BULLET, text: "•", alignment: AlignmentType.LEFT,
      style: { paragraph: { indent: { left: 720, hanging: 360 } } } }] }],
  },
  sections: [{
    properties: {
      titlePage: true,
      page: {
        size: { width: 11906, height: 16838 },
        margin: { top: Math.round(2.5 * CM), bottom: Math.round(2.5 * CM), left: Math.round(2.5 * CM), right: Math.round(2.5 * CM),
          header: Math.round(1.25 * CM), footer: Math.round(1.25 * CM) },
      },
    },
    headers: { default: header, first: new Header({ children: [empty()] }) },
    footers: { default: footer, first: new Footer({ children: [empty()] }) },
    children: [...cover, ...toc, ...intro, ...content],
  }],
});

Packer.toBuffer(doc).then((b) => {
  fs.writeFileSync(outPath, b);
  fs.writeFileSync(outPath + ".headings.json", JSON.stringify(indexEntries));
  console.log("ok", outPath);
});
