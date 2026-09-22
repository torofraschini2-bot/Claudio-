// Renderiza una etiqueta de envío por cada pedido de pedidos.json.
// Uso: node generar.mjs   →   salida/etiqueta-<archivo>.png (2160 x 2160)
import { chromium } from 'playwright';
import { readFile } from 'node:fs/promises';
import { fileURLToPath } from 'node:url';
import path from 'node:path';

const aqui = path.dirname(fileURLToPath(import.meta.url));
const plantilla = 'file://' + path.join(aqui, 'etiqueta-envio.html');
const pedidos = JSON.parse(await readFile(path.join(aqui, 'pedidos.json'), 'utf8'));

const navegador = await chromium.launch();
const pagina = await navegador.newPage({
  viewport: { width: 1080, height: 1080 },
  deviceScaleFactor: 2,
});

for (const pedido of pedidos) {
  await pagina.goto(plantilla);
  await pagina.evaluate((p) => window.cargar(p), pedido);
  await pagina.evaluate(() => document.fonts.ready);
  const destino = path.join(aqui, 'salida', `etiqueta-${pedido.archivo}.png`);
  await pagina.screenshot({ path: destino });
  console.log('✓', path.relative(aqui, destino));
}

await navegador.close();
