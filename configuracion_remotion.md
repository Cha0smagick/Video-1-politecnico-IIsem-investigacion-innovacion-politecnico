# Configuración de Remotion (prerequisito de la skill `generate-video`)

> Documento de apoyo para la sesión nueva de opencode. La skill `generate-video`
> requiere un proyecto Remotion funcional antes de poder generar el video.

---

## 1. Prerequisitos

| Requisito | Versión mínima | Cómo verificar |
|---|---|---|
| Node.js | 18+ | `node -v` (en PowerShell: `node --version`) |
| npm | 8+ (viene con Node) | `npm -v` |

Si Node no está instalado: descargar el instalador LTS desde
https://nodejs.org/es/download (Windows: `.msi`), instalar y **reiniciar la terminal**
para que `node` y `npm` queden en el PATH.

---

## 2. Crear el proyecto Remotion

Ejecutar desde la carpeta del proyecto (usar `;` en PowerShell, no `&&`):

```powershell
cd "D:\UNIVERSIDADES\0. maestria Politcenico gran colombiano\II SEM - Gestion tecnologica e innovacvion\Video - corte II"
npx create-video@latest mi-video
```

- `mi-video` es el nombre de la carpeta del proyecto (puede cambiarse).
- Si pregunta qué plantilla usar → elegir **"Blank"** (proyecto vacío).
- Si pregunta por npm → `y`.

### Estructura resultante

```
mi-video/
├── package.json
├── src/
│   ├── index.ts        # punto de entrada (registerRoot)
│   ├── Root.tsx        # define la Composition
│   └── Video.tsx       # el componente del video (React)
├── public/             # assets estáticos (imágenes, audio, fuentes)
├── remotion.config.ts
└── tsconfig.json
```

---

## 3. Verificar que funciona

```powershell
cd mi-video
npm run dev
```

- Se abre el **Remotion Studio** en `http://localhost:3000`.
- Debe verse la composición de ejemplo renderizada.
- Para salir: `Ctrl+C`.

---

## 4. Exportar el video (comando que usará la skill)

```powershell
npx remotion render Video out/video.mp4
```

- `Video` = id de la Composition (definido en `Root.tsx`).
- `out/video.mp4` = ruta de salida (se crea automáticamente).
- Opciones útiles: `--codec=h264` (por defecto), `--crf=18` (mayor calidad),
  `--scale=2` (resolución doble, p. ej. 2160p si la comp es 1080p).

---

## 5. Lo que la skill `generate-video` espera

- Un proyecto Remotion **ya creado y funcional** en la carpeta de trabajo.
- La skill lee la composición y sus props, genera los prompts de imágenes
  (Nano Banana) y edita `Video.tsx` para producir el video final.
- Si `GOOGLE_AI_API_KEY` NO está definida, la skill **omite** la generación de
  imágenes IA y trabaja solo con el layout/animaciones de Remotion.

### Definir la API key (opcional, para imágenes Nano Banana Pro)

```powershell
$env:GOOGLE_AI_API_KEY = "TU_CLAVE_AQUI"
```

(Se puede obtener en https://aistudio.google.com/apikey — se pierde al cerrar
la terminal; para persistirla en la sesión: `setx GOOGLE_AI_API_KEY "TU_CLAVE_AQUI"`)

---

## 6. Notas para Windows / PowerShell

- **No usar `&&`** en PowerShell → separar comandos con `;`.
- Si `npx` no reconoce el comando, ejecutar con `npx --yes`.
- Errores de permisos de npm en Windows → usar la versión de Node instalada
  con el instalador oficial (no consolas con permisos restringidos).
- Node 18 o inferior puede requerir flags: si `npm run dev` falla por memoria,
  usar `NODE_OPTIONS=--max-old-space-size=4096` antes del comando.

---

## Referencia

- Documentación oficial: https://www.remotion.dev/docs
- Instalación: https://www.remotion.dev/docs/the-fundamentals
- Skill `generate-video` (instalada): `C:\Users\USER\.config\opencode\skills\generate-video\`