# Formato de entrega (Modelos y Sistemas II)

Configuración pedida por la cátedra para todas las entregas:

| Elemento | Configuración |
|---|---|
| Hoja | A4 |
| Márgenes | 2,5 cm en los cuatro lados |
| Encabezado y pie de página | a 1,25 cm del borde |
| Título | 12 pt, negrita |
| Subtítulos | 11 pt, negrita |
| Cuerpo | 11 pt, justificado, interlineado 1,5 |
| Fondo | marca de agua con el escudo (`recursos/watermark.png`) |

Fuente usada: Arial. Las tablas usan 11 pt con interlineado sencillo para que no se alarguen de más.

## Cómo regenerar el Word

```bash
python3 gen_svgs.py ../img                    # diagramas en SVG (solo para este TP)
python3 gen_drawio.py ../img/TP_Ciclo_de_Vida.drawio   # los mismos diagramas, editables en draw.io
node build_docx.js ../TP_Ciclo_de_Vida.md <carpeta-con-pngs-y-recursos> ../TP_Ciclo_de_Vida.docx [pages.json]
```

`build_docx.js` toma el `.md` del TP y arma la portada, el índice, el encabezado, el pie con número de página
y la marca de agua. Para una nueva actividad se cambian los datos de la portada y la introducción dentro del script.
