# Tema 2: Condicionales y funciones

## Para qué sirve este tema

Un test es una decisión: si el resultado es el esperado, pasa; si no, falla.
Los **condicionales** son cómo Python toma esa decisión.
Las **funciones** permiten escribir una validación una sola vez y usarla
con muchos datos distintos. Cada test de Playwright es una función.

---

## 1. Condicionales: `if` / `elif` / `else`

```python
if edad < 18:
    print("FALLA - menor de edad")
elif edad > 120:
    print("FALLA - fuera de rango")
else:
    print("OK")
```

- `if condición:` → si se cumple, hace lo de abajo.
- `elif otra_condición:` → si lo anterior no se cumplió, pero esto sí.
- `else:` → en cualquier otro caso.
- Python evalúa de arriba hacia abajo y entra **solo en el primero** que se cumple.

**Reglas que Python no perdona**
- La línea del `if` / `elif` / `else` termina con **dos puntos** (`:`).
- Lo de adentro lleva **4 espacios** de sangría. VS Code los pone solo
  al apretar Enter después de los dos puntos.

### Comparadores

| Símbolo | Significa |
|---|---|
| `==` | es igual a (uno solo `=` es para guardar en una variable) |
| `!=` | es distinto de |
| `>` / `<` | mayor / menor que |
| `>=` / `<=` | mayor o igual / menor o igual |
| `in` | está contenido en: `"@" in email` |

### Combinar condiciones

| Palabra | Significa | Ejemplo |
|---|---|---|
| `and` | se tienen que cumplir **todas** | `email_ok and password_ok` |
| `or` | alcanza con **una** | `es_admin or es_tester` |
| `not` | invierte el resultado | `not email_ok` |

### Utilidad que usé
- `len(texto)` → cuántos caracteres tiene un texto. `len("abc123")` da `6`.

---

## 2. Funciones

```python
def validar_password(una_password):
    if len(una_password) >= 8:
        return True
    else:
        return False
```

- `def` define la función. `validar_password` es su nombre.
- `una_password` es el **parámetro**.
- `return` es el resultado que la función **devuelve**.
- Definir una función **no la ejecuta**. Se ejecuta cuando la **llamo**:

```python
validar_password("abc123")
```

### Parámetros: campos vacíos que se llenan al llamar

Es como un caso de prueba parametrizado:

> Login con usuario **[usuario]** y password **[password]**

Los parámetros **no salen de ninguna variable de antes**. Son campos vacíos
que se llenan **en cada llamada**, por orden de posición:

```python
def validar_usuario(nombre, un_email, una_password, una_edad):
    ...

validar_usuario("Usuario 3", "caro@prueba.com", "123", 40)
```

| Parámetro | Valor en esta llamada |
|---|---|
| `nombre` | `"Usuario 3"` |
| `un_email` | `"caro@prueba.com"` |
| `una_password` | `"123"` |
| `una_edad` | `40` |

- Los nombres de los parámetros solo existen **adentro** de la función.
- Si agrego un parámetro nuevo, **tengo que actualizar todas las llamadas**.
- Los números van **sin comillas** (`40`); los textos, con comillas.

### `return` no es lo mismo que `print`

- `return` **devuelve** el resultado a quien llamó la función. No muestra nada.
- `print` **muestra** algo en la terminal.
- Para ver lo que devuelve una función suelta: `print(validar_edad(25))`.
- Si guardo el resultado en una variable, guarda lo que devolvió (`True`/`False`),
  no el dato original:

```python
email_ok = validar_email(un_email)   # email_ok vale True o False
```

### Funciones que usan otras funciones

```python
def validar_usuario(nombre, un_email, una_password, una_edad):
    email_ok = validar_email(un_email)
    password_ok = validar_password(una_password)
    edad_ok = validar_edad(una_edad)

    if email_ok and password_ok and edad_ok:
        print(f"{nombre}: PASA")
    else:
        print(f"{nombre}: FALLA | email OK: {email_ok} | password OK: {password_ok} | edad OK: {edad_ok}")
```

`validar_usuario` no conoce las reglas: se las pide a cada función chica.
Si mañana cambia el mínimo de la password, lo corrijo en **un solo lugar**.

---

## 3. Técnica para entender o depurar: `print` adentro

Cuando no entiendo qué hace una función, pongo un `print` adentro, al principio,
para ver qué valores recibió. Es como mirar un log:

```python
    print(f"  Recibí -> nombre: {nombre} | un_email: {un_email}")
```

Cuando ya no lo necesito, lo borro o lo comento con **Cmd + /**.

---

## 4. Método de trabajo (igual que testear una tarjeta)

1. **Antes de ejecutar**, anoto el resultado esperado de cada caso.
2. Ejecuto.
3. Comparo esperado contra obtenido.
4. Si no coinciden, busco dónde se toma la decisión (el `if`) y qué valores llegaron.
5. Corrijo y hago **retest** de todos los casos, no solo del que falló.

---

## 5. Errores que tuve y cómo los resolví

| Lo que vi | Causa | Solución |
|---|---|---|
| Buscaba de dónde salían `un_email` y `una_password` | Pensaba que eran variables de antes | Son parámetros: se llenan en cada llamada |
| Esperaba ver el email en `email OK:` | `email_ok` guarda lo que devuelve la función | Guarda `True`/`False`, no el dato |
| `validar_edad(25)` no mostraba nada | `return` no muestra en pantalla | Envolverlo en `print(...)` |
| Usuario 4 (edad 15) daba **PASA** | Agregué `edad_ok`, pero no lo sumé al `if` | `if email_ok and password_ok and edad_ok:` |

**Lección:** cuando agrego un dato nuevo a una validación, reviso que se
calcule **y** que se use en la condición.