# VS Code: configuración y uso

## Por qué VS Code y no TextEdit

- Guarda texto plano, sin formato oculto.
- Vista previa de Markdown: veo cómo va a quedar en GitHub.
- Muestra en qué rama estoy, abajo a la izquierda.
- Tiene Terminal integrada: trabajo todo en una sola ventana.

## Configuración que hice (una sola vez)

**Comando `code` en la Terminal**

- Cmd + Shift + P → `shell command` → **Install 'code' ... in PATH**.
  A la pregunta de instalar Copilot CLI, respondí **No**.
- Cerrar y reabrir la Terminal. Verificar con `code --version`.

**Confiar en la carpeta del repo (Workspace Trust)**

- Abajo a la izquierda, **Restricted Mode** → **Trust**.
- Por qué: VS Code limita funciones en carpetas que no conoce.
  Solo confío en carpetas mías. Nunca en código bajado de internet sin revisar.
- Síntoma de no haberlo hecho: letras con acento marcadas con un recuadro.

**Auto Save**

- Menú **File** → **Auto Save** (con tilde). Guarda solo al dejar de escribir.

**Copilot (IA de GitHub)**

- No inicié sesión y cerré el panel Chat. Mientras aprendo, no quiero que me complete
  las cosas. Lo vemos en la etapa 4.

## Uso diario

- `code archivo.md` → abrir o crear un archivo.
- `code .` → abrir la carpeta actual entera.
- **Terminal → New Terminal** → Terminal integrada, ya parada en la carpeta del repo.
- **Cmd + Shift + V** → vista previa de Markdown.
- **Cmd + Shift + P** → paleta de comandos: buscar cualquier acción de VS Code por nombre.
- **Cmd + A** → seleccionar todo (para reemplazar el contenido de un archivo).
- Abajo a la izquierda → rama actual.

## Extensiones instaladas

Regla: **pocas y útiles**. Cada extensión suma ruido, y algunas hacen el trabajo
que quiero aprender.

**Python** (Microsoft)

- Para qué: colorea el código, marca errores mientras escribo, corre scripts y tests.
- Trae incluidas Pylance y Python Debugger.
- Cuándo la uso: desde la etapa 2.

**markdownlint** (David Anson)

- Para qué: marca problemas de formato en archivos `.md`
  (títulos, listas, espacios de más).
- Cuándo la uso: al escribir o corregir guías. Los avisos aparecen subrayados;
  pasando el mouse por encima explica qué corregir.

**Spanish – Code Spell Checker** (Street Side Software)

- Para qué: corrector ortográfico en español.
- Si marca palabras técnicas (`commit`, `push`): clic en la palabra →
  bombita amarilla → agregar al diccionario.

**Descartadas por ahora**

- GitLens: demasiada información. Primero domino Git desde la Terminal.
- Copilot y otros asistentes de IA: etapa 4.

## Cómo instalar una extensión de forma segura

1. **Cmd + Shift + X** → panel de extensiones.
2. Buscar por nombre.
3. **Verificar el publicador** (tilde azul) y la cantidad de descargas.
   Las extensiones ejecutan código en mi Mac: hay copias truchas con nombres parecidos.
4. **Install**.
