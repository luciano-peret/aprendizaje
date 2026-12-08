# Conflictos: qué son y cómo resolverlos

## Qué es un conflicto

Un conflicto pasa cuando **dos ramas cambiaron lo mismo de forma distinta**
y Git no puede decidir solo con cuál quedarse. Entonces frena y te pide que elijas vos.

No es un error ni se rompió nada: es Git preguntando.

## Cómo te enterás

- **En GitHub:** el PR dice **"This branch has conflicts that must be resolved"**
  y no te deja mergear.
- **En la Terminal:** al hacer `git merge` aparece
  `CONFLICT (content): Merge conflict in archivo`.

## Mi caso real (ejemplo)

1. Creé la rama `cierro-etapa-1` y commiteé cambios en `notas-git.md` **en la rama**.
2. Después volví a `main` e hice **otra vez** cambios en `notas-git.md`, distintos, y los subí a `main`.
3. Al abrir el PR, las dos versiones de `notas-git.md` chocaron.

**Lección:** un cambio vive en una sola rama. Si hacés el mismo cambio en dos lugares, después chocan.

## Cómo resolverlo (en tu Mac)

La idea: traer `main` a tu rama, elegir qué versión queda y volver a subir la rama.
El PR se actualiza solo.

### 1. Pararte en tu rama

```
git switch nombre-de-tu-rama
```

### 2. Traer `main` a tu rama

```
git merge main
```

Aparece el aviso de `CONFLICT`. Es lo esperado.

### 3. Ver qué archivos están en conflicto

```
git status
```

Los archivos en conflicto aparecen como `both modified`.

### 4. Elegir qué versión queda

Tenés tres opciones según el caso:

**A. Quedarte con la versión de `main`** (lo que hice en mi caso: la de `main` era la buena)

```
git checkout main -- archivo
```

**B. Quedarte con la versión de tu rama**

```
git checkout nombre-de-tu-rama -- archivo
```

**C. Combinar las dos a mano** (cuando cada versión tiene algo que querés conservar)

1. Abrí el archivo con `code archivo`. VS Code marca las partes en conflicto así:

```
<<<<<<< HEAD
lo que tiene tu rama
=======
lo que tiene main
>>>>>>> main
```

2. Arriba de cada bloque, VS Code muestra botones:
   - **Accept Current Change** → queda lo de tu rama.
   - **Accept Incoming Change** → queda lo de `main`.
   - **Accept Both Changes** → quedan las dos partes, una debajo de la otra.
3. También podés editar a mano. Lo importante es que **no quede ninguna**
   línea `<<<<<<<`, `=======` ni `>>>>>>>`.
4. Guardá y marcá el conflicto como resuelto:

```
git add archivo
```

En las opciones A y B no hace falta el `git add`: `git checkout ... -- archivo` ya deja el archivo preparado.

### 5. Verificar

```
git status
```

Tiene que decir **"All conflicts fixed but you are still merging"**.

### 6. Cerrar el merge con un commit

```
git commit -m "Resuelvo conflicto en archivo: dejo la versión de main"
```

### 7. Subir la rama

```
git push
```

### 8. Verificar en GitHub

Recargá el PR (Cmd + R):

- **Conversation:** tiene que decir **"No conflicts with base branch"**.
- **Files changed:** tienen que quedar solo los cambios que esperabas.

Recién ahí, mergeá.

## Si te arrepentís a mitad de camino

Antes del commit del paso 6, podés cancelar todo y volver a como estabas antes del `git merge`:

```
git merge --abort
```

## Otros tipos de conflicto que te vas a cruzar

**Un lado borró el archivo y el otro lo modificó**
- `git status` lo muestra como `deleted by us` o `deleted by them`.
- Si querés **conservarlo**: `git add archivo`.
- Si querés **borrarlo**: `git rm archivo`.
- Después, igual que antes: commit y push.

**Las dos ramas crearon un archivo con el mismo nombre**
- Aparece como `both added`.
- Se resuelve igual que el caso normal: opción A, B o C.

**Conflictos chicos en GitHub**
- GitHub tiene un botón **Resolve conflicts** para editar directo en la web.
- Sirve para cambios simples. Para aprender y para casos grandes, mejor en tu Mac.

## Cómo evitar conflictos

- Arrancá cada rama desde `main` actualizado (`git switch main` + `git pull`).
- Un cambio vive en una sola rama.
- Ramas cortas: creá, cambiá, PR y merge el mismo día si podés.
- Si `main` cambió mientras trabajabas, traelo a tu rama antes del PR (`git merge main`).