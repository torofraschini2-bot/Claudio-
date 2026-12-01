import zxingcpp, csv, glob, sys
from PIL import Image
out, pages = sys.argv[1], sys.argv[2:]
esperados = [r[0] for r in list(csv.reader(open(f"{out}/codigos_arielle.csv", encoding="utf-8-sig"), delimiter=";"))[1:]]
ok = 0
for code in esperados:
    f = glob.glob(f"{out}/png/{code}_*.png")[0]
    r = zxingcpp.read_barcodes(Image.open(f))
    ok += (len(r) == 1 and r[0].text == code and r[0].format == zxingcpp.BarcodeFormat.EAN13)
print("PNG leídos OK:", ok, "/", len(esperados))
leidos = []
for p in pages:
    img = Image.open(p)
    W, H = img.size
    # recortar cada tarjeta (3x6) para leer una por una
    for t in zxingcpp.read_barcodes(img): leidos.append(t.text)
print("PDF leídos:", len(leidos), "únicos", len(set(leidos)), "coinciden:", set(leidos) == set(esperados))
