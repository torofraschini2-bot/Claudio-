# Códigos de barras de Arielle (uso en almacenes y dietéticas)

Códigos EAN-13 **propios de Arielle, no emitidos por GS1**. Sirven para comercios
que escanean y cargan el producto en su sistema. Las cadenas grandes de
supermercados suelen exigir códigos GS1 (prefijo 773).

## Qué hay en esta carpeta

| Archivo | Para qué |
|---|---|
| `planilla_codigos_arielle.pdf` | Planilla de 3 hojas con los 48 productos para entregar a cada comercio |
| `codigos_arielle.csv` | La lista en formato planilla (se abre con Excel) para cargar en sistemas |
| `svg/` | Un código por producto en formato vectorial, para el diseño de etiquetas |
| `png/` | El mismo código en imagen de 600 dpi |
| `generador/` | Script que arma todo de nuevo a partir del catálogo |

## Cómo está armado el número

```
170  27435  2  001  0
 │     │    │   │   └─ dígito de control (se calcula solo)
 │     │    │   └───── número del producto dentro de la categoría (001 a 999)
 │     │    └───────── categoría
 │     └────────────── "Arielle" (A-R-I-E-L en el teclado del teléfono)
 └──────────────────── prefijo del rango 140–199, que GS1 tiene reservado y sin asignar a ningún país
```

Categorías: 1 Dulces · 2 Salados · 3 Para cocinar · 4 Congelados · 5 Para cocinar sin gluten.

## Reglas para no romperlo

1. **Un código por producto y presentación.** Si sale el pan lactal de 900 g, lleva un número nuevo.
2. **Nunca reutilizar un número.** Si un producto se discontinúa, su código queda retirado.
3. Los productos nuevos toman el **siguiente número libre de su categoría**.
4. Al imprimir, no achicar el código por debajo del **80 %** del tamaño de los archivos (unos 30 mm de ancho de barras)
   y dejar margen blanco a los costados.
