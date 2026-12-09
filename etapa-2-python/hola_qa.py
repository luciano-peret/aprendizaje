# Mi primer script Python aplicado a QA

# Variables: guardan un dato con un nombre
nombre_tester = "Luciano"
caso_de_prueba = "Login con usuario valido"
pasos_ejecutados = 5
tiempo_en_segundos = 12.5
paso_ok = True

# print muestra un texto en la terminal
print("Tester:", nombre_tester)
print("Caso:", caso_de_prueba)

#f-string: texto con variables adentro, entre llaves {}
print (f"Se ejecutaron {pasos_ejecutados} pasos en {tiempo_en_segundos} segundos")
print (f"Resultado OK?: {paso_ok}")

# type() dice de que tipo es cada dato
print(type(nombre_tester))
print(type(pasos_ejecutados))
print(type(tiempo_en_segundos))
print(type(paso_ok))


id_bug = "BUG-001"
severidad = "Alta"
reintentos = 3
reproducible = True
promedio_por_paso = tiempo_en_segundos / pasos_ejecutados


print(f"{id_bug} | Severidad: {severidad} | Reintentos: {reintentos} | Reproducible: {reproducible}")
print(f"Promedio por paso: {promedio_por_paso} segundos")