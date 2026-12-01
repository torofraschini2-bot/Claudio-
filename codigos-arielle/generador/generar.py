import json, csv, re, os, sys
from barcode import EAN13
from barcode.writer import SVGWriter, ImageWriter
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
from reportlab.pdfgen import canvas
from reportlab.graphics.barcode.eanbc import Ean13BarcodeWidget
from reportlab.graphics.shapes import Drawing
from reportlab.graphics import renderPDF
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont

src, out = sys.argv[1], sys.argv[2]
prods = json.load(open(src))
PREFIJO = "170"      # rango reservado por GS1, sin asignar a ningún país
EMPRESA = "27435"    # A-R-I-E-L en el teclado del teléfono
CATS = {"Dulces": "1", "Salados": "2", "Para cocinar": "3", "Congelados": "4", "Para cocinar sin gluten": "5"}

def digito_control(d12):
    s = sum(int(c) * (3 if i % 2 else 1) for i, c in enumerate(d12))
    return str((10 - s % 10) % 10)

filas, cont = [], {}
for p in sorted(prods, key=lambda p: CATS[p["categoria"]]):
    c = CATS[p["categoria"]]
    cont[c] = cont.get(c, 0) + 1
    d12 = PREFIJO + EMPRESA + c + f"{cont[c]:03d}"
    pres = re.sub(r"\s*\(aclaración[^)]*\)", "", p["presentacion"]).strip()
    filas.append(dict(codigo=d12 + digito_control(d12), categoria=p["categoria"], producto=p["nombre"],
                      presentacion=pres, precio=p["precio"], id_web=p["id"]))
assert len({f["codigo"] for f in filas}) == len(filas)

os.makedirs(f"{out}/svg", exist_ok=True); os.makedirs(f"{out}/png", exist_ok=True)
with open(f"{out}/codigos_arielle.csv", "w", newline="", encoding="utf-8-sig") as fh:
    w = csv.writer(fh, delimiter=";")
    w.writerow(["Código de barras", "Categoría", "Producto", "Presentación", "Precio (UYU)", "ID web"])
    for f in filas:
        w.writerow([f["codigo"], f["categoria"], f["producto"], f["presentacion"], f["precio"], f["id_web"]])

opts = dict(module_width=0.33, module_height=22.85, quiet_zone=3.63, font_size=10, text_distance=4)
for f in filas:
    nombre = f"{f['codigo']}_{f['id_web']}"
    EAN13(f["codigo"][:12], writer=SVGWriter()).save(f"{out}/svg/{nombre}", dict(opts))
    EAN13(f["codigo"][:12], writer=ImageWriter()).save(f"{out}/png/{nombre}", dict(opts, dpi=600))

# PDF: planilla para entregar a los comercios
pdfmetrics.registerFont(TTFont("DV", "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"))
pdfmetrics.registerFont(TTFont("DVB", "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"))
W, H = A4
cv = canvas.Canvas(f"{out}/planilla_codigos_arielle.pdf", pagesize=A4)
cv.setTitle("Arielle - Códigos de barras"); cv.setAuthor("Arielle")
COLS, ROWS = 3, 6
mx, top, bottom = 12 * mm, 26 * mm, 12 * mm
cw, ch = (W - 2 * mx) / COLS, (H - top - bottom) / ROWS
por_hoja = COLS * ROWS
paginas = (len(filas) + por_hoja - 1) // por_hoja
for i, f in enumerate(filas):
    k = i % por_hoja
    if k == 0:
        if i: cv.showPage()
        cv.setFont("DVB", 14); cv.drawString(mx, H - 15 * mm, "Arielle · Sin gluten — Códigos de barras de productos")
        cv.setFont("DV", 8.5)
        cv.drawString(mx, H - 20 * mm, "Codificación interna de Arielle (EAN-13). Escanear o cargar el número en el sistema del comercio.")
        cv.drawRightString(W - mx, 8 * mm, f"Hoja {i // por_hoja + 1} de {paginas}")
    col, row = k % COLS, k // COLS
    x0, y0 = mx + col * cw, H - top - (row + 1) * ch
    cv.setStrokeColorRGB(.8, .8, .8); cv.setLineWidth(.4); cv.roundRect(x0 + 1.5 * mm, y0 + 1.5 * mm, cw - 3 * mm, ch - 3 * mm, 2 * mm)
    cv.setFillColorRGB(0, 0, 0)
    cv.setFont("DVB", 8.2)
    from reportlab.lib.utils import simpleSplit
    ty = y0 + ch - 7 * mm
    for ln in simpleSplit(f["producto"], "DVB", 8.2, cw - 8 * mm)[:2]:
        cv.drawCentredString(x0 + cw / 2, ty, ln); ty -= 3.6 * mm
    cv.setFont("DV", 7.2); cv.drawCentredString(x0 + cw / 2, ty - 0.4 * mm, f"{f['presentacion']} · ${f['precio']}")
    wdg = Ean13BarcodeWidget(f["codigo"][:12]); wdg.barWidth = 0.33 * mm; wdg.barHeight = 18 * mm; wdg.fontSize = 8.5
    x1, y1, x2, y2 = wdg.getBounds(); d = Drawing(x2 - x1, y2 - y1); d.add(wdg)
    renderPDF.draw(d, cv, x0 + (cw - (x2 - x1)) / 2 - x1, y0 + 5 * mm - y1)
cv.save()
for f in filas: print(f["codigo"], f["categoria"][:12].ljust(12), f["producto"], "|", f["presentacion"])
