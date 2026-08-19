// generar_imagenes.mjs
// Genera las 12 imágenes del guion usando Puter.js (Nano Banana Pro) — modelo User-Pays, sin API keys.
//
// Uso:
//   node generar_imagenes.mjs               → genera las 12 escenas (consume créditos del usuario Puter)
//   node generar_imagenes.mjs --test        → test_mode: true (imágenes de muestra, NO consume créditos)
//   node generar_imagenes.mjs --solo=3      → solo la escena 3 (índice 1-based)
//   node generar_imagenes.mjs --test --solo=1   → prueba gratis de la escena 1 (recomendado primero)
//
// Auth: usa PUTER_AUTH_TOKEN si está definido; si no, abre el navegador para login en puter.com (getAuthToken).
import { init, getAuthToken } from "@heyputer/puter.js/src/init.cjs";
import fs from "node:fs/promises";
import path from "node:path";
import { fileURLToPath } from "node:url";

const __dirname = path.dirname(fileURLToPath(import.meta.url));
const OUT_DIR = path.resolve(__dirname, "..", "out", "assets", "generated");

const MODELO = "google/gemini-3-pro-image-preview"; // Nano Banana Pro (mejor calidad de texto/consistencia)

const args = process.argv.slice(2);
const TEST_MODE = args.includes("--test");
const soloArg = args.find((a) => a.startsWith("--solo="));
const SOLO = soloArg ? parseInt(soloArg.split("=")[1], 10) : null;

// Prompts EXACTOS del guion (cada uno incluye la base de estilo: flat vector, navy #0B1026, amber/cyan, no text)
const ESCENAS = [
  {
    id: "escena_01_portada",
    prompt:
      "Flat modern vector illustration, deep navy background, warm amber and cyan accents, a lone silhouetted person looking up at a glowing saucer-shaped UFO in a starry night sky, cinematic wide shot, minimalist geometric style, 16:9, no text",
  },
  {
    id: "escena_02_dato",
    prompt:
      "Flat modern vector illustration, deep navy background, amber and cyan accents, an open laptop showing a bar chart of rising UFO reports, floating data cards and a database icon, person analyzing data, minimalist geometric composition, 16:9, no text",
  },
  {
    id: "escena_03_pregunta",
    prompt:
      "Flat modern vector illustration, deep navy background, amber and cyan accents, a large question mark in the center surrounded by orbiting icons: calendar, map pin, clock, lightbulb shape, geometric minimalist composition, 16:9, no text",
  },
  {
    id: "escena_04_variables",
    prompt:
      "Flat modern vector illustration, deep navy background, amber and cyan accents, a central highlighted circle labeled with an hourglass icon connected by lines to four smaller circles with icons: geometric shape, calendar, map pin, clock, diagram layout, minimalist, 16:9, no text",
  },
  {
    id: "escena_05_hipotesis1",
    prompt:
      "Flat modern vector illustration, deep navy background, amber and cyan accents, comparison of a small glowing light orb and a large dark triangle craft, a stopwatch icon between them showing different times, geometric minimalist composition, 16:9, no text",
  },
  {
    id: "escena_06_hipotesis2",
    prompt:
      "Flat modern vector illustration, deep navy background, amber and cyan accents, a calendar showing the month of July highlighted, a rising bar chart peaking in summer, small moon and stars icons, night sky, minimalist geometric composition, 16:9, no text",
  },
  {
    id: "escena_07_hipotesis3",
    prompt:
      "Flat modern vector illustration, deep navy background, amber and cyan accents, a map of the United States with glowing dots concentrated on the coasts and big cities, a population density heatmap overlay in amber, minimalist geometric composition, 16:9, no text",
  },
  {
    id: "escena_08_hipotesis4",
    prompt:
      "Flat modern vector illustration, deep navy background, amber and cyan accents, a human head silhouette with a glowing brain and clock icons, a winding dotted path from a small UFO to a report form getting longer, memory reconstruction concept, minimalist, 16:9, no text",
  },
  {
    id: "escena_09_diagrama",
    prompt:
      "Flat modern vector illustration, deep navy background, amber and cyan accents, a central core panel connected by arrows to an inner ring of icons (hourglass, shape, map, calendar) and an outer ring of icons (crowd of people, TV screen, weather cloud, starry sky, newspaper), two-layer system diagram, minimalist, 16:9, no text",
  },
  {
    id: "escena_10_complejidad",
    prompt:
      "Flat modern vector illustration, deep navy background, amber and cyan accents, a network of interconnected nodes and arrows forming a loop, a feedback cycle icon, emergent pattern of dots forming a wave, system complexity concept, minimalist geometric composition, 16:9, no text",
  },
  {
    id: "escena_11_metodologia",
    prompt:
      "Flat modern vector illustration, deep navy background, amber and cyan accents, a four-step process flow: magnifying glass over data table, funnel filter icon, bar chart with checkmark, layered pyramid model icon, minimalist geometric composition, 16:9, no text",
  },
  {
    id: "escena_12_cierre",
    prompt:
      "Flat modern vector illustration, deep navy background, amber and cyan accents, a person looking up at the starry sky with a calm smile, small UFO far away in the horizon, hopeful and curious mood, minimalist geometric composition, 16:9, no text",
  },
];

async function fileExists(p) {
  try {
    await fs.access(p);
    return true;
  } catch {
    return false;
  }
}

async function main() {
  console.log(`Modelo: ${MODELO} | test_mode: ${TEST_MODE} | total escenas: ${ESCENAS.length}`);
  if (SOLO) console.log(`Solo escena: ${SOLO}`);

  await fs.mkdir(OUT_DIR, { recursive: true });

  // Autenticación: token de entorno o login por navegador
  let puter;
  if (process.env.PUTER_AUTH_TOKEN) {
    puter = init(process.env.PUTER_AUTH_TOKEN);
    console.log("Autenticado con PUTER_AUTH_TOKEN.");
  } else {
    console.log("Sin PUTER_AUTH_TOKEN — abriendo navegador para login en puter.com...");
    const authToken = await getAuthToken();
    puter = init(authToken);
    console.log("Login completado.");
  }

  for (let i = 0; i < ESCENAS.length; i++) {
    const escena = ESCENAS[i];
    if (SOLO && i + 1 !== SOLO) continue;

    const outFile = path.join(OUT_DIR, `${escena.id}.png`);
    if (await fileExists(outFile)) {
      console.log(`SKIP ${escena.id} (ya existe)`);
      continue;
    }

    process.stdout.write(`Generando ${escena.id} (${i + 1}/${ESCENAS.length})... `);
    try {
      const img = await puter.ai.txt2img(escena.prompt, {
        model: MODELO,
        ratio: { w: 1920, h: 1080 },
        test_mode: TEST_MODE,
      });

      // En Node, img es un PuterImage con .src = data URL (ej: data:image/png;base64,...)
      const dataUrl = img.src || img.toString();
      const base64 = dataUrl.split(",")[1];
      if (!base64) throw new Error("No se pudo extraer base64 del resultado");
      const buffer = Buffer.from(base64, "base64");
      await fs.writeFile(outFile, buffer);
      console.log(`OK -> ${path.relative(process.cwd(), outFile)} (${(buffer.length / 1024).toFixed(0)} KB)`);
    } catch (err) {
      console.error(`FAIL: ${err.message}`);
    }
  }

  console.log("\nListo. Imágenes en:", OUT_DIR);
}

main().catch((err) => {
  console.error("Error fatal:", err);
  process.exit(1);
});