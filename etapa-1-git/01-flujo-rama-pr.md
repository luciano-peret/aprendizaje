# Flujo de trabajo: de una rama a un Pull Request

## Para qué sirve

Es la forma en que se trabaja en equipo. Nadie cambia `main` directamente:
cada cambio se hace en una **rama**, se sube a GitHub y se pide unirlo a `main`
con un **Pull Request (PR)**, donde se revisa antes de aceptarlo.

Usalo **siempre** que quieras cambiar algo del repo: un archivo nuevo,
una corrección, una nota.

## Ideas clave antes de empezar

- **`main`** es la versión oficial del repo.
- **Una rama** es una copia completa de `main` en el momento en que la creás.
  Tiene todos los archivos: podés editar cualquiera desde ahí.
- **Los cambios sin commitear viajan con vos** cuando cambiás de rama.
  Recién quedan guardados en una rama cuando hacés el commit.
- **Un cambio vive en una sola rama.** Si hacés el mismo cambio en dos ramas,
  después chocan (ver `02-conflictos.md`).
- **Git distingue mayúsculas:** `PROGRESO.md` y `progreso.md` son distintos para Git.
  Si apretás Tab y el nombre no se completa, está mal escrito.

## El circuito completo

### 1. Arrancar desde `main` actualizado

```
git switch main
git pull
```

- **Por qué:** la rama nueva se crea a partir de donde estás parado.
  Si `main` está desactualizado, tu rama nace vieja.
- **Cómo verifico:** abajo a la izquierda en VS Code dice `main`.

### 2. Crear la rama

```
git switch -c nombre-de-la-rama
```

- **Nombre:** corto, en minúsculas, con guiones y que diga qué vas a hacer.
  Ejemplos: `agrego-guias`, `corrijo-readme`.
- **Si ya existe** (`fatal: a branch named ... already exists`):
  pasate a ella sin el `-c` → `git switch nombre-de-la-rama`.
- **Cómo verifico:** abajo a la izquierda en VS Code aparece el nombre de la rama.

### 3. Hacer el cambio

```
code ruta/del/archivo.md
```

- **Si el archivo existe**, `code` lo abre y editás lo que necesites.
- **Si el archivo no existe**, `code` lo crea vacío y lo abre.
- Guardás con Cmd + S (o se guarda solo con Auto Save).

**Si la tarea toca varios archivos, editalos todos en esta misma rama.**
Una rama es para una tarea, no para un archivo.

Ejemplo: crear una guía nueva y agregar su link en `PROGRESO.md`.

1. `code etapa-1-git/05-vscode.md` → creás la guía y la guardás.
2. `code PROGRESO.md` → agregás el link y guardás.
3. Repetís `code` con cada archivo que la tarea necesite.
   Cada uno se abre en una pestaña nueva de VS Code.
4. Antes del `add`, `git status` tiene que mostrar **todos** los archivos que tocaste.

**Si te olvidaste algo después del commit o del push:** mientras el PR no esté
mergeado, editás, hacés `add` + `commit` + `git push` en la misma rama
y el PR se actualiza solo.

**Si la rama ya se mergeó:** arrancá una rama nueva desde `main`.

### 4. Revisar qué cambió

```
git status
```

- Tiene que decir `On branch nombre-de-la-rama`.
- Tu archivo aparece en rojo como `modified` (existente) o `untracked` (nuevo).
- **Si dice otra rama:** frená antes de seguir. El commit queda en la rama donde estás parado.

### 5. Preparar el cambio

```
git add ruta/del/archivo.md
```

- Se hace **cada vez** que cambiás un archivo, sea nuevo o existente.
- Para preparar todos los cambios juntos: `git add .` (el punto = "todo lo de esta carpeta").
  Usalo solo después de revisar con `git status` que no haya nada que no quieras subir.
- **Cómo verifico:** `git status` muestra el archivo en verde, bajo
  `Changes to be committed`.

### 6. Guardar el cambio (commit)

```
git commit -m "Agrego guía del flujo de ramascode etapa-1-git/05-vscode.md y PR"
```

- **Mensaje:** que diga qué cambiaste, empezando con un verbo
  (Agrego, Corrijo, Actualizo, Borro). Dentro de meses lo vas a leer en el historial.

### 7. Subir la rama a GitHub

Primera vez que subís esta rama:

```
git push -u origin nombre-de-la-rama
```

Las siguientes veces, desde la misma rama:

```
git push
```

- `origin` = tu repo en GitHub. `-u` deja la rama conectada para los próximos push.
- Al final, la salida trae un link **"Create a pull request"**.

### 8. Abrir el Pull Request

1. Abrí el link que te dio el push.
2. Verificá arriba: `base: main` ← `compare: nombre-de-la-rama`.
3. Título (viene del commit) y una descripción corta de qué y por qué.
4. **Create pull request**.

### 9. Revisar el cambio

Pestaña **Files changed**:

- Verde = líneas agregadas. Rojo = líneas borradas.
- Tienen que aparecer **solo** los archivos y cambios que esperabas.
- **Si aparece algo que no esperabas: no mergees.** Primero averiguá qué es.
  Comando útil: `git log --oneline main..nombre-de-la-rama`
  (lista los commits que tiene la rama y le faltan a `main`).

### 10. Unir a `main` (merge)

En la pestaña **Conversation**:

1. Tiene que decir **"No conflicts with base branch"**.
   Si dice que hay conflictos → `02-conflictos.md`.
2. **Merge pull request** → **Confirm merge**.
3. **Delete branch** (borra la rama en GitHub; sus cambios ya quedaron en `main`).

### 11. Volver a `main` y limpiar

```
git switch main
git pull
git branch -d nombre-de-la-rama
git fetch --prune
git branch -a
```

- `git pull`: trae el merge a tu Mac (el merge se hizo en GitHub, no en tu Mac).
- `git branch -d`: borra la rama local. Solo deja si ya está mergeada.
- `git fetch --prune`: borra la "foto vieja" de la rama que borraste en GitHub.
- **Cómo verifico:** `git branch -a` muestra solo `main` y `origin/main`.

## El circuito en una línea

**main actualizado → rama → cambio → status → add → commit → push → PR →
revisar Files changed → merge → volver a main → pull → limpiar**

## Errores comunes

**`fatal: a branch named '...' already exists`**
- Qué significa: la rama ya existe.
- Qué hacer: `git switch nombre` (sin `-c`).

**`Changes not staged for commit`** al hacer commit
- Qué significa: hay cambios, pero no pasaron por `git add`.
- Qué hacer: `git add archivo`. Si ya lo hiciste, revisá que el nombre esté
  bien escrito (mayúsculas incluidas).

**`nothing to commit, working tree clean`**
- Qué significa: Git no ve ningún cambio.
- Qué hacer: revisá que hayas guardado el archivo y que estés en la carpeta correcta.

**`fatal: The current branch ... has no upstream branch`** al hacer push
- Qué significa: es el primer push de esa rama.
- Qué hacer: `git push -u origin nombre-de-la-rama`.

**`error: the branch '...' is not fully merged`** al hacer `git branch -d`
- Qué significa: la rama tiene cambios que no están en `main`.
- Qué hacer: no la fuerces. Revisá si el PR se mergeó y si hiciste `git pull` en `main`.

**GitHub dice "This branch has conflicts"**
- Qué hacer: ver `02-conflictos.md`.

**Aparece `dquote>` después de un commit**
- Qué significa: quedó una comilla abierta (pusiste comillas dobles dentro del mensaje).
- Qué hacer: Ctrl + C para cancelar y reescribirlo. Dentro del mensaje usá
  comillas simples o ninguna.

**`fatal: '...' does not appear to be a git repository`** al hacer push
- Qué significa: falta `origin`. Git tomó el nombre de la rama como si fuera el repo.
- Qué hacer: `git push -u origin nombre-de-la-rama`.

**`fatal: a branch named '...' already exists`** al querer borrar una rama
- Qué significa: escribiste `git branch nombre` sin `-d`, y eso intenta crearla.
- Qué hacer: `git branch -d nombre`.