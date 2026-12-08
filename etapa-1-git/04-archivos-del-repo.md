# Archivos del repo: qué es cada uno y para qué sirve

## Cómo llega cualquier archivo a GitHub

Todos llegan por el mismo camino, sin excepción:

**crear o editar el archivo → `git add` → `git commit` → `git push`**

Si un archivo no pasó por los tres pasos, GitHub no lo tiene.
Hoy, siempre a través de una rama y un PR (ver `01-flujo-rama-pr.md`).

## `README.md`: la presentación del repo

- **Qué es:** el archivo que GitHub muestra automáticamente en la página
  principal del repo, debajo de la lista de archivos.
- **De dónde salió:** fue mi primer commit en la etapa 0
  (`Primer commit: agrego README`).
- **Para qué sirve:** es lo primero que lee alguien que entra al repo,
  por ejemplo un reclutador. Explica qué es el repo y qué hay adentro.
- **Cómo se alimenta:** a mano, como cualquier archivo. No se actualiza solo.
  Conviene actualizarlo cuando cierro una etapa.

## `.gitignore`: lo que Git no tiene que subir

- **Qué es:** una lista de archivos que Git tiene que **ignorar**: no los muestra
  en `git status` y no se pueden agregar por error.
- **De dónde salió:** lo creé en la etapa 1 con dos líneas:
  - `.DS_Store` → archivo basura que crea la Mac en cada carpeta.
  - `.env` → donde se guardan claves y tokens. **Nunca se sube.**
- **Cómo llegó a GitHub:** como cualquier archivo (`add` → `commit` → `push`).
  Se sube a propósito, para que las reglas valgan para cualquiera que use el repo.
- **Cómo se alimenta:** agregando una línea por cada archivo o tipo de archivo a ignorar.
  Ejemplo: `*.log` ignora todos los archivos que terminan en `.log`.
- **Ojo:** solo funciona con archivos que Git todavía no sigue.
  Si un archivo ya se subió, agregarlo al `.gitignore` no lo borra de GitHub.
  Por eso los secretos se ignoran **antes** de crearlos.
- **Por qué no lo veo con `ls`:** los archivos que empiezan con punto son **ocultos**.
  - En la Terminal: `ls -a` (de *all*) los muestra.
  - En Finder: **Cmd + Shift + .** los muestra u oculta.
  - En VS Code se ven siempre.

## `PROGRESO.md`: el índice del plan

- **Qué es:** el resumen de qué estudié en cada etapa y dónde está cada guía.
- **Para qué sirve:** saber dónde quedé y encontrar rápido la guía que necesito.
- **Cómo se alimenta:** se actualiza al cerrar cada tema o etapa.

## Carpetas `etapa-N-tema/`: las guías

- Una carpeta por etapa, con una guía por tema.
- Las guías explican **cómo y cuándo** se usa cada cosa, para poder hacer
  los desafíos solo.
- Se numeran (`01-`, `02-`...) para que aparezcan en orden.

## `.git/`: la base de datos del repo (no tocar)

- Carpeta oculta que crea `git init`. Ahí Git guarda todo el historial, las ramas y la configuración.
- **No se edita a mano ni se borra:** si la borro, la carpeta deja de ser un repo
  y pierdo el historial local.
- No se sube a GitHub como archivo: GitHub tiene su propia copia del historial.