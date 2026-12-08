# Ayuda memoria de comandos

Ordenado por situación: buscá lo que querés hacer.
Para el paso a paso completo, ver `01-flujo-rama-pr.md`.

## Cómo leer un comando

```
git switch -c agrego-guias
```

- `git` → el programa.
- `switch` → la acción.
- `-c` → una **opción** que cambia el comportamiento (acá: crear la rama).
- `agrego-guias` → sobre qué actúa.

**Opciones:**
- Un guion va con una letra: `-c`, `-m`, `-d`, `-u`, `-a`.
- Dos guiones van con una palabra: `--oneline`, `--prune`, `--abort`.
- Muchas veces son la misma opción escrita de dos formas: `-m` = `--message`.
- Para ver las opciones de un comando: `git switch -h` (o el comando que sea).

## Moverme en la Terminal

- `cd ~/aprendizaje` → entrar a la carpeta del repo.
- `ls` → ver qué archivos hay en la carpeta.
- `mkdir nombre` → crear una carpeta.
- **Tab** → completa nombres de archivos y carpetas. Si no completa, está mal escrito
  (distingue mayúsculas).
- **Flecha arriba** → repite el último comando.

## Abrir y crear archivos

- `code archivo.md` → abrir en VS Code. Si no existe, lo crea.
- `code .` → abrir toda la carpeta actual en VS Code.
- `touch archivo.md` → crear un archivo vacío sin abrirlo.
- **Cmd + Shift + V** en VS Code → vista previa de Markdown.

## Ver en qué estado estoy

- `git status` → en qué rama estoy y qué archivos cambiaron.
  **Usalo antes de cada `add` y cada `commit`.**
- `git branch` → mis ramas. El `*` marca dónde estoy.
- `git branch -a` → mis ramas y las de GitHub.
- `git log --oneline` → historial de commits, uno por línea, del más nuevo al más viejo.
- `git log --oneline main..mi-rama` → commits que tiene mi rama y le faltan a `main`.

## Guardar un cambio

- `git add archivo` → preparar un archivo para el commit.
- `git add .` → preparar todos los cambios (revisar antes con `git status`).
- `git commit -m "Verbo + qué cambié"` → guardar la foto en el historial.

## Trabajar con ramas

- `git switch -c nombre` → crear una rama y pasarme a ella.
- `git switch nombre` → pasarme a una rama que ya existe.
- `git switch main` → volver a `main`.
- `git branch -d nombre` → borrar una rama local ya mergeada.

## Sincronizar con GitHub

- `git push -u origin nombre` → subir una rama por primera vez.
- `git push` → subir commits de una rama que ya está conectada.
- `git pull` → traer a mi Mac lo que cambió en GitHub.
- `git fetch --prune` → actualizar info de GitHub y borrar fotos viejas de ramas borradas.

## Resolver conflictos

Detalle completo en `02-conflictos.md`.

- `git merge main` → traer `main` a mi rama.
- `git checkout main -- archivo` → quedarme con la versión de `main` de ese archivo.
- `git checkout mi-rama -- archivo` → quedarme con la versión de mi rama.
- `git merge --abort` → cancelar el merge y volver a como estaba.

## Borrar archivos del repo

- `git rm archivo` → borra el archivo y deja el borrado preparado para el commit.

## Crear un repo desde cero (lo hice en la etapa 0)

- `mkdir nombre && cd nombre` → crear la carpeta y entrar.
- `git init` → convertir la carpeta en un repo de Git.
- (crear archivos, `add`, primer `commit`)
- `gh repo create nombre --public --source=. --push` → crear el repo en GitHub
  y subirlo, todo en un paso (usa GitHub CLI).

## Configuración (se hace una sola vez por máquina)

- `git config --global user.name "Nombre"` → mi nombre en los commits.
- `git config --global user.email "mail"` → mi mail en los commits
  (uso el mail privado `noreply` de GitHub).
- `gh auth login` → conectar la Terminal con mi cuenta de GitHub.