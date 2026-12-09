# Tema 1: Entorno de Python, variables y print

## Para qué sirve este tema

Todo lo que viene después (leer archivos, llamar APIs, Playwright) es Python.
Antes de automatizar hay que tener un Python actualizado, un entorno propio
para el repo y entender cómo se guardan y se muestran los datos.

---

## 1. Qué Python usar en la Mac

- La Mac trae un Python 3.9 en `/usr/bin/python3`. **No lo uso**:
  lo usa el sistema y esa versión ya no tiene soporte.
- Instalé Python 3.13 con Homebrew (una sola vez):

```
brew install python@3.13
```

- Ese Python se llama con `python3.13`. Para verificarlo: `python3.13 --version`.

**Cuándo lo vuelvo a necesitar:** solo si instalo una máquina nueva.

---

## 2. Entorno virtual (`.venv`)

**Qué es:** una carpeta dentro del repo con un Python propio.
Las librerías que instale (requests, playwright) quedan ahí adentro
y no se mezclan con el resto de la Mac.

**Se crea una sola vez por proyecto**, parado en la carpeta del repo:

```
python3.13 -m venv .venv
```

**Se activa cada vez que abro una terminal nueva:**

```
source .venv/bin/activate
```

- Sé que está activo porque el renglón de la terminal empieza con `(.venv)`.
- Con el entorno activo uso `python` a secas (ya es el 3.13).
- VS Code suele activarlo solo al abrir una terminal. Si no veo `(.venv)`,
  ejecuto el `source` de arriba.
- Para desactivarlo: `deactivate`.

**Nunca se sube a GitHub:** `.venv/` está en el `.gitignore`.

---

## 3. Ejecutar un script

Parado en la raíz del repo (`aprendizaje`), con `(.venv)` activo:

```
python etapa-2-python/hola_qa.py
```

Se pone la ruta del archivo desde la carpeta donde estoy parado.

---

## 4. Variables y tipos de dato

Una variable es un nombre que guarda un dato, como una celda con título
en una planilla. Se crea con `=`:

```python
caso_de_prueba = "Login con usuario válido"
```

| Tipo    | Qué guarda           | Ejemplo en QA                    |
|---------|----------------------|----------------------------------|
| `str`   | texto, entre comillas | `"BUG-001"`, una URL, un mensaje |
| `int`   | número entero        | `5` pasos, status code `200`     |
| `float` | número con decimales | `12.5` segundos                  |
| `bool`  | `True` o `False`     | si un paso pasó o no             |

- `type(variable)` me dice de qué tipo es un dato.
- **Los decimales van con punto** (`12.5`), nunca con coma.
- Los nombres de variables van en minúscula y con guion bajo: `tiempo_en_segundos`.

**Regla de automatización:** un dato se escribe una sola vez en una variable
y después se reutiliza. Nunca escribir el mismo número a mano en dos lugares.

```python
# Bien: si cambian los pasos, el promedio se actualiza solo
promedio_por_paso = tiempo_en_segundos / pasos_ejecutados

# Mal: si cambian los pasos, este número queda desactualizado
promedio_por_paso = 12.5 / 5
```

---

## 5. Mostrar datos: `print` y f-strings

- `print("Tester:", nombre_tester)` muestra varios valores separados por espacio.
- Un **f-string** es un texto con una `f` adelante y variables entre llaves:

```python
print(f"{id_bug} | Severidad: {severidad} | Reproducible: {reproducible}")
```

Todo lo que está fuera de las llaves sale tal cual. Lo de adentro se
reemplaza por el valor de la variable.

**Cuándo lo uso:** para ver qué está pasando adentro del script y para
armar mensajes de resultado (por ejemplo, en un reporte de prueba).

---

## 6. Comentarios

- Una línea que empieza con `#` es un comentario: Python la ignora.
- Para comentar o descomentar varias líneas: las selecciono y aprieto **Cmd + /**.
- **No uso `'''` para comentar código.** Funciona como truco, pero todo lo
  que queda adentro deja de ejecutarse, y las variables de ahí desaparecen.

---

## 7. Errores que tuve y cómo los resolví

| Lo que vi                          | Causa                                   | Solución                          |
|------------------------------------|-----------------------------------------|-----------------------------------|
| `Promedio por paso: (12, 1.0)`     | Escribí `12,5` con coma                 | Decimales con punto: `12.5`       |
| Faltaban textos en la línea del bug | No los puse dentro del f-string         | Todo el texto fijo va dentro de las comillas |
| No podía usar variables de arriba  | Estaban dentro de `'''`                 | Sacar las `'''`, comentar con Cmd + / |
| `Caso Login...` sin los dos puntos | Faltaba `:` dentro de `"Caso:"`         | Comparar salida esperada contra obtenida |

**Método:** ejecutar, leer la salida, compararla con lo esperado y corregir
de a una cosa por vez.

---

## 8. Git en este tema

- `git switch -c rama` y `git checkout -b rama` hacen lo mismo.
  Uso `switch`, que es el comando nuevo y solo sirve para ramas.
- `git diff archivo` muestra qué cambió (`-` borrado, `+` agregado).
  Si aparece `:` abajo, salgo con la tecla **q**.
- `git add archivo1 carpeta2` agrega solo lo que nombro (no todo como `git add .`).
- **Un commit por tema:** el cambio de formato de `05-vscode.md` fue en un
  commit aparte del código de Python.
- Los avisos de markdownlint en **Problems** son sugerencias de formato,
  no errores. No toco **Quick Fix** salvo que quiera ese cambio.

---

## Checklist para arrancar una sesión de práctica

1. Abrir VS Code → **File → Open Folder** → `aprendizaje`.
2. **Terminal → New Terminal**. Verificar que el renglón empiece con `(.venv)`.
3. Traer lo último y crear la rama del tema:

```
git switch main
git pull
git switch -c nombre-de-la-rama
```