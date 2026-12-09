# Constante universal de los gases ideales en el Sistema Internacional: J / (mol * K)
R = 8.314

print("=== SIMULADOR DE COMPRESIÓN DE GAS IDEAL EN UN CILINDRO ===")

# ==============================================================================
# 1. QUÍMICA: Mezcla de gases por fracción molar, masa molar y moles totales
# ==============================================================================
print("\n--- 1. DATOS DE QUÍMICA ---")
cantidad_gases = int(input("Ingrese el número de gases en la mezcla: "))

# Validamos con while que exista al menos un gas
while cantidad_gases <= 0:
    print("Error: Debe ingresar al menos 1 gas.")
    cantidad_gases = int(input("Ingrese el número de gases en la mezcla: "))

masa_total = float(input("Ingrese la masa total del gas en el cilindro (en gramos): "))

# Usamos un ciclo while para verificar que las fracciones molares sumen 1.0
fracciones_correctas = False
while not fracciones_correctas:
    masa_molar_promedio = 0.0
    suma_fracciones = 0.0

    # Ciclo for para pedir los datos de cada componente de la mezcla
    for i in range(1, cantidad_gases + 1):
        print(f"\nGas #{i}:")
        masa_molar = float(input("  Masa molar (g/mol): "))
        fraccion_molar = float(input("  Fracción molar (ej. 0.4): "))

        suma_fracciones = suma_fracciones + fraccion_molar
        # La masa molar de la mezcla es la suma ponderada por fracción molar
        masa_molar_promedio = masa_molar_promedio + (fraccion_molar * masa_molar)

    # Verificamos con if si la suma es igual a 1 (con un pequeño margen por decimales)
    if abs(suma_fracciones - 1.0) <= 0.001:
        fracciones_correctas = True
    else:
        print(f"\nError: Las fracciones molares suman {suma_fracciones:.3f} y deben sumar 1.0. Intente de nuevo.")

# Cálculo del número total de moles: n = masa / masa_molar
n = masa_total / masa_molar_promedio

print(f"\n-> Masa molar de la mezcla: {masa_molar_promedio:.2f} g/mol")
print(f"-> Moles totales (n): {n:.4f} mol")


# ==============================================================================
# 2. MECÁNICA (PRIMER INTEGRANTE): Fuerza del pistón, carrera y trabajo (W)
# ==============================================================================
print("\n--- 2. DATOS MECÁNICOS DEL CILINDRO ---")
temperatura = float(input("Ingrese la temperatura constante de la compresión lenta (en Kelvin, K): "))
area_piston = float(input("Ingrese el área del pistón (en m^2): "))
vol_inicial = float(input("Ingrese el volumen inicial (en m^3): "))
vol_final = float(input("Ingrese el volumen final (en m^3): "))

# Validamos con while que el volumen final sea menor al inicial (compresión)
while vol_final >= vol_inicial or vol_final <= 0:
    print("Error: En una compresión el volumen final debe ser mayor a 0 y menor al inicial.")
    vol_final = float(input("Ingrese nuevamente el volumen final (en m^3): "))

pasos = int(input("Ingrese la cantidad de pasos para simular la compresión: "))
while pasos <= 0:
    print("Error: El número de pasos debe ser mayor que 0.")
    pasos = int(input("Ingrese la cantidad de pasos: "))

# Cálculo de la carrera total del pistón: desplazamiento lineal = dV_total / Área
carrera = (vol_inicial - vol_final) / area_piston

# Variación de volumen en cada paso (magnitud positiva para el trabajo de compresión)
delta_v = (vol_inicial - vol_final) / pasos

volumen_actual = vol_inicial
trabajo_total = 0.0

print("\n--- SIMULACIÓN PASO A PASO ---")
# Ciclo for para calcular presión, fuerza y trabajo acumulado en cada paso
for paso in range(1, pasos + 1):
    # Ecuación de gas ideal: P = (n * R * T) / V
    presion = (n * R * temperatura) / volumen_actual

    # Fuerza ejercida sobre el pistón: F = P * A
    fuerza = presion * area_piston

    # Trabajo en este paso: W_paso = P * delta_V
    trabajo_paso = presion * delta_v
    trabajo_total = trabajo_total + trabajo_paso

    print(f"Paso {paso}: V = {volumen_actual:.4f} m^3 | P = {presion:.2f} Pa | F = {fuerza:.2f} N")

    # Actualizamos el volumen restando el delta_v correspondiente a la compresión
    volumen_actual = volumen_actual - delta_v


# ==============================================================================
# 3. MECÁNICA (SEGUNDO INTEGRANTE): Potencia y eficiencia del motor
# ==============================================================================
print("\n--- 3. DATOS DEL MOTOR ---")
eficiencia = float(input("Ingrese la eficiencia del motor (valor entre 0.01 y 1.0, ej. 0.80): "))

# Validamos con while que la eficiencia esté en el rango válido (0, 1]
while eficiencia <= 0 or eficiencia > 1:
    print("Error: La eficiencia debe ser mayor que 0 y menor o igual a 1.")
    eficiencia = float(input("Ingrese la eficiencia del motor (entre 0.01 y 1.0): "))

tiempo = float(input("Ingrese el tiempo total que tarda la compresión (en segundos): "))
while tiempo <= 0:
    print("Error: El tiempo debe ser mayor a 0 segundos.")
    tiempo = float(input("Ingrese el tiempo total (en segundos): "))

# Energía que debe entregar el motor: Energía = W / eficiencia
energia_motor = trabajo_total / eficiencia

# Potencia promedio del motor: Potencia = Energía / tiempo
potencia_motor = energia_motor / tiempo


# ==============================================================================
# RESULTADOS FINALES
# ==============================================================================
print("\n==============================================")
print("             RESUMEN DE RESULTADOS            ")
print("==============================================")
print(f"Moles totales de gas (n):       {n:.4f} mol")
print(f"Carrera del pistón:             {carrera:.4f} m")
print(f"Trabajo del pistón (W):         {trabajo_total:.2f} J")
print(f"Energía entregada por motor:    {energia_motor:.2f} J")
print(f"Potencia promedio del motor:    {potencia_motor:.2f} W")
print("==============================================")