# 00 - Flujo de trabajo (guía fija)

Esta guía tiene todo lo que se repite en cada tema.
Lo nuevo de cada tema está en su propio resumen (01, 02, ...).
Si algo de este flujo cambia, se actualiza acá.

---

## A. Arrancar una sesión

**Dónde:** VS Code.

1. Abrir VS Code. Si no abre `aprendizaje`: **File → Open Folder... → aprendizaje → Open**.
2. **Terminal → New Terminal**.
3. Verificar que el renglón empiece con `(.venv)`. Si no:

```
source .venv/bin/activate
```

4. En la **terminal de VS Code**, de a un comando:

```
git switch main
git pull
git switch -c nombre-de-la-rama
```

- `git switch main` → me paro en la rama principal.
- `git pull` → bajo lo último de GitHub.
- `git switch -c ...` → creo la rama del tema y me paso a ella.

**Nombre de rama:** `etapa-N-tema-N` para temas (ej. `etapa-2-tema-3`),
o un nombre que diga qué hago (ej. `agrego-guia-flujo`).

---

## B. Crear un archivo

Una de estas dos formas (no las dos):

- **Desde VS Code:** clic derecho sobre la carpeta → **New File...** → nombre → Enter.
- **Desde la terminal de VS Code:** `code etapa-2-python/nombre.py`

**Nombres:**
- Scripts de Python: minúscula y guion bajo → `validar_usuario.py`
- Resúmenes: número de dos cifras + guiones → `03-archivos.md`

---

## C. Ejecutar un script

**Dónde:** terminal de VS Code, con `(.venv)` activo, parado en `aprendizaje`.

```
python etapa-2-python/nombre.py
```

**Método (igual que testear una tarjeta):**
1. **Antes** de ejecutar, anoto el resultado esperado de cada caso.
2. Ejecuto y comparo esperado contra obtenido.
3. Si no coinciden: busco dónde se toma la decisión y pongo un `print`
   para ver qué valores llegan.
4. Corrijo y hago **retest** de todos los casos.

---

## D. Cerrar un tema: commit, push, PR y limpieza

**Dónde:** terminal de VS Code (pasos 1 a 5 y 9 a 13) y navegador (pasos 6 a 8).

1. Ver qué cambió:

```
git status
```

2. **Leer el resultado.** Agrego solo lo que aparece en `git status`
   (modificado o nuevo), nombrando los archivos o la carpeta:

```
git add etapa-2-python
```

3. Volver a mirar que esté todo en verde (listo para commitear):

```
git status
```

4. Commit con un mensaje que diga qué se hizo:

```
git commit -m "Etapa 2 tema N: descripción corta"
```

5. Subir la rama (la primera vez, con `-u`):

```
git push -u origin nombre-de-la-rama
```

6. **Navegador:** Cmd + clic en el link que muestra el push → título y descripción
   → **Create pull request**.
7. Pestaña **Files changed**: revisar que estén solo los archivos esperados.
8. **Conversation** → **Merge pull request** → **Confirm merge** → **Delete branch**.

9. Volver a `main`:

```
git switch main
```

10. Bajar el merge:

```
git pull
```

11. Borrar la rama local (la `-d` solo borra si ya está mergeada):

```
git branch -d nombre-de-la-rama
```

12. Limpiar referencias a ramas borradas en GitHub:

```
git fetch --prune
```

13. Verificar que solo quede `main`:

```
git branch -a
```

**Errores comunes:**
- Hacer `git add` de algo que no aparece en `git status`: no hace nada, pero sobra.
- Hacer `git add` después del commit: ya está guardado, no hace falta.
- Mezclar en un commit cosas de temas distintos: mejor un commit por cada cosa.

---

## E. Cuándo tocar el `.gitignore`

- Ya tiene: `.DS_Store`, `.env`, `.venv/`.
- **No se toca en cada tema.** Es un archivo de reglas permanente.
- Solo se edita cuando aparece un **tipo de archivo nuevo** que no se sube
  (por ejemplo, reportes o capturas que genere Playwright en la etapa 3).
- Si lo edito, aparece en `git status` como modificado, y ahí sí va en el `git add`.

---

## F. Si algo sale mal

- `:` abajo de la terminal (después de `git diff` o `git log`): salir con **q**.
- `fatal: pathspec ... did not match any files`: el nombre no coincide.
  Ver el nombre real con `ls etapa-2-python`.
- No aparece `(.venv)`: `source .venv/bin/activate`.
- Un archivo modificado que no esperaba: ver qué cambió con
  `git diff ruta/archivo` y decidir si va en un commit aparte o se descarta.