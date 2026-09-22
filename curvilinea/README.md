# Curvilínea — Etiquetas de envío

Misma medida que la pieza "Datos de cliente" de Rancho Doble:
1080 × 1080, exportada a 2160 × 2160 px.

| Archivo | Qué es |
|---|---|
| `etiqueta-envio.html` | Plantilla: nombre, dirección, teléfono y monto a cobrar |
| `pedidos.json` | Un objeto por envío; `archivo` define el nombre del PNG |
| `generar.mjs` | Genera `salida/etiqueta-<archivo>.png` para cada pedido |
| `fuentes/` | Cormorant Garamond (SIL OFL 1.1) |

En `direccion`, ` | ` parte el texto en dos renglones.

## Nueva etiqueta

1. Agregar el pedido a `pedidos.json`.
2. `node generar.mjs` (requiere `playwright`).

El logotipo es tipográfico (CURVILÍNEA en Cormorant Garamond con una curva
beige). Si hay un archivo de logo oficial, reemplazar el bloque `.cabecera`.
