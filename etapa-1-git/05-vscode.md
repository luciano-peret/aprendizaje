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