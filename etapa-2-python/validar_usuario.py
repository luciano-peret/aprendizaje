# Tema 2: condicionales (if / elif / else)

# Datos de un usuario de prueba
email = "tester@prueba.com"
password = "abc123"
edad = 25

# 1) Validar que el mail tenga @
if "@" in email:
    print("Email: OK")
else:
    print("Email: Falla - no tiene @")    

# 2)Validar largo minimo de la contraseña (8 caracteres)   
# len() cuenta cuantos caracteres tiene un texto
largo_password = len(password)
if largo_password >= 8:
    print("Password: OK")
else:
    print(f"Password: FALLA - tiene {largo_password} caracteres y el minimo es 8")

# 3) Validad la edad con varios casos
if edad < 18:
    print("Edad: FALLA - es menor de edad")
elif edad > 120:
    print("Edad: FALLA - valor fuera de rango")
else:
    print("Edad: OK")    


# ---- Funciones ----
print("--- Validando con funciones ---")

def validar_email(un_email):
    if "@" in un_email:
        return True
    else:
        return False

def validar_password(una_password):
    if len(una_password) >= 8:
        return True
    else:
        return False    

# Llamar a las funciones con distintos datos
print(validar_email("tester@prueba.com"))    
print(validar_email("testerprueba.com"))
print(validar_password("abc123"))
print(validar_password("claveSegura1"))

print ("--- Validando edad ---")

def validar_edad(una_edad):
    if una_edad >= 18 and una_edad <= 120:
        return True
    else:
        return False

print(validar_edad(25))

# ---- Una función que usa las otras dos ---
print("--- Validando usuarios completos ---")

def validar_usuario(nombre, un_email, una_password, una_edad):
    print(f"  Recibí -> nombre: {nombre} | un_email: {un_email} | una_password: {una_password} | una_edad {una_edad}")
    email_ok = validar_email(un_email)
    password_ok = validar_password(una_password)
    edad_ok = validar_edad(una_edad)

    if email_ok and password_ok and edad_ok:
        print(f"{nombre}: PASA")
    else:
        print(f"{nombre}: FALLA | email OK: {email_ok} | password OK: {password_ok} | edad OK: {edad_ok}")

# Misma funcion, 3 usuarios distintos
validar_usuario("Usuario 1", "ana@prueba.com", "claveSegura1", 30)
validar_usuario("Usuario 2", "betoprueba.com", "claveSegura1", 25)
validar_usuario("Usuario 3", "caro@prueba.com", "123", 40)
validar_usuario("Usuario 4", "dani@prueba.com", "claveSegura1", 15)




