# Proyecto final - Grupo 9
 Grupo 9: Gas ideal en un cilindro con pistón - 
Simulación de compresión lenta de un gas ideal en un cilindro con pistón. 

## Integrantes y Roles

- Juan José Patiño Benevides (Mecánica): Modelado de la geometría del cilindro, cálculo de presión instantánea, fuerza sobre el pistón (F = PA), carrera total y trabajo mecánico (W). 
- María Lucía Pinzón Cifuentes (Mecánica): Cálculo de la energía entregada por el motor (*E*<sub>motor</sub> = *W*/η) y potencia promedio durante la compresión.
- Diego Alexander Ruiz Caballero (Química): Cálculo de la masa molar promedio de mezclas gaseosas, validación de fracciones molares y cantidad de sustancia (n).

## Modelo Físico y Químico

El programa trabaja estrictamente en unidades del Sistema Internacional (SI) con *R* = 8.314 J/(mol·K):

| Módulo | Concepto | Ecuación |
| :--- | :--- | :--- |
| **Química** | Masa molar promedio | *M*<sub>mezcla</sub> = ∑<sub>*i*=1</sub><sup>*k*</sup> *y*<sub>*i*</sub> · *M*<sub>*i*</sub> &nbsp;&nbsp; con &nbsp;&nbsp; ∑ *y*<sub>*i*</sub> = 1 |
| **Química** | Moles totales | *n* = *m*<sub>total</sub> / *M*<sub>mezcla</sub> |
| **Mecánica I** | Carrera del pistón | *L* = (*V*<sub>inicial</sub> − *V*<sub>final</sub>) / *A* |
| **Mecánica I** | Presión y Fuerza por paso | *P* = (*nRT*) / *V* &nbsp;&nbsp;;&nbsp;&nbsp; *F* = *P* · *A* |
| **Mecánica I** | Trabajo acumulado | *W* = ∑ *P* · Δ*V* |
| **Mecánica II** | Energía y Potencia del motor | *E*<sub>motor</sub> = *W* / η &nbsp;&nbsp;;&nbsp;&nbsp; *P*<sub>motor</sub> = *E*<sub>motor</sub> / *t* |

## Explicación del Código

El cuaderno fue construido de manera secuencial, avanzando desde las definiciones matemáticas básicas hasta la integración de un simulador interactivo controlado por consola, donde:

En primer lugar, se importó la librería estándar de matemáticas mediante `import math` con el propósito de disponer del valor exacto de la constante π (`math.pi`), indispensable para calcular la geometría circular del cilindro sin recurrir a aproximaciones manuales, posteriormente, se definió la función `calcular_geometria_cilindro(radio, longitud)`, la cual recibe las dimensiones del cilindro y aplica `area = math.pi * (radio**2)` junto con `volumen = area * longitud` para retornar tanto el área transversal del pistón como el volumen ocupado por el gas, teniendo en la celda siguiente una prueba rápida con valores de referencia (`0.1` m y `0.5` m) formateando la salida con `round(..., 5)` para redondear a 5 decimales y verificar la precisión del cálculo.

A continuación, se implementó la celda correspondiente a la mezcla gaseosa mediante `calcular_moles_mezcla(masa_g1, masa_molar_1, masa_g2, masa_molar_2)`, wn ella se calculan los moles individuales dividiendo cada masa entre su masa molar (utilizando expresiones condicionales `if masa_molar > 0 else 0.0` para evitar errores de división por cero) y luego se suman para obtener los moles totales (*n*<sub>total</sub>) y las fracciones molares (*y*<sub>1</sub> y *y*<sub>2</sub>). Esta celda también cuenta con su bloque de verificación usando masas equivalentes a 1 mol de N<sub>2</sub> (28.01 g) y 1 mol de O<sub>2</sub> (32.00 g).

Luego, se programaron tres celdas sucesivas para completar el núcleo físico del sistema, cada una acompañada de su respectiva celda de prueba individual:
* **Cálculo de presión (`calcular_presion`):** Implementa la ecuación de estado de los gases ideales mediante `presion = (moles * R * temperatura) / volumen`, fijando la constante universal en `R = 8.314` J/(mol·K).
* **Fuerza y trabajo por paso (`calcular_trabajo_paso`):** Como la presión cambia a medida que se comprime el gas, el recorrido se divide en pequeños avances (`delta_x`). En cada paso, la función calcula la fuerza que ejerce el gas sobre el pistón (`fuerza = presion * area`), el volumen comprimido en ese tramo (`delta_volumen = area * delta_x`) y el trabajo mecánico realizado en ese instante (`trabajo_paso = presion * delta_volumen`).
* **Consumo del motor (`calcular_motor`):** Determina la energía requerida dividiendo el trabajo acumulado entre la eficiencia (`energia_motor = trabajo_total / eficiencia`) y calcula la potencia promedio dividiendo dicha energía entre el tiempo transcurrido.

Una vez definidas las funciones base, se incorporó la celda de pruebas unitarias automatizadas `probar()`, la cual evalúa 5 escenarios con resultados teóricos conocidos. Para validar cada caso, el código compara el valor calculado frente al esperado mediante una tolerancia de error absoluto (`abs(calculado - esperado) < 1e-4`), imprimiendo `OK` o `ERROR` en consola.

En las siguientes celdas se añadieron las funciones de control geométrico, seguridad y validación de datos:
* **`calcular_carrera(longitud_inicial, longitud_final)`:** Calcula el desplazamiento total del pistón (`longitud_inicial - longitud_final`), pero utiliza un bloque `if/else` para comprobar que la longitud inicial sea mayor o igual que la final; de lo contrario, muestra una advertencia y devuelve `0.0` (comportamiento verificado en la celda siguiente con los valores `200` y `300`).
* **`evaluar_alerta(presion, presion_limite, fuerza, fuerza_limite)`:** Emplea una estructura `if / elif / else` para comparar la presión y la fuerza instantanea contra los límites operativos, clasificando el estado del sistema como `CRÍTICO` (si ambos superan el umbral), `ALERTA` (si se excede uno de los dos) o `NORMAL`, lo cual se comprueba en la celda posterior con tres casos límite.
* **`validacion_entradas(entrada, minimo, maximo, es_entero)`:** Utiliza un bucle infinito `while True` que captura la entrada como texto (`.strip()`), verifica con `.isdigit()` que corresponda a un número positivo válido y comprueba que se encuentre dentro del intervalo `[minimo, maximo]` antes de retornar el valor convertido a `int` o `float`.

Posteriormente, se creó la función `simular_sistema(parametros)`, la cual recibe los datos iniciales del sistema en un diccionario, divide el recorrido total en partes iguales (`avance_paso = (longitud_actual - parametros["longitud_final"]) / parametros["max_pasos"]`) y usa un ciclo `while` para ir comprimiendo el gas paso a paso, en cada vuelta del ciclo se llaman las funciones anteriores (geometría, presión, trabajo, motor y alertas) para ir sumando el trabajo y la energía total, mientras se guardan los resultados de cada paso en la lista `historial`, deteniendo el proceso con un `break` si `evaluar_alerta()` detecta que se superó algún límite de seguridad. Finalmente, en la siguiente celda se prueba su funcionamiento usando un diccionario llamado `datos_prueba`.

En las tres celdas posteriores se estructuraron las salidas y reportes del programa:
* **`mostrar_tabla(resultados, intervalo)`:** Recorre la lista `historial` mediante un ciclo `for` con saltos definidos por `intervalo` (`range(0, len(datos), intervalo)`) e imprime cada paso alineado en columnas usando cadenas formateadas (`f-strings`).
* **`mostrar_resumen(resultados)`:** Analiza todo el historial mediante un ciclo `for` para identificar los valores mínimos, máximos y finales de presión y fuerza, además de reportar el motivo de parada y los totales energéticos.
* **`comparar_escenarios(escenarios)`:** Verifica que existan al menos dos simulaciones guardadas (`len(escenarios) < 2`) y extrae los dos últimos registros (`escenarios[-2]` y `escenarios[-1]`) para desplegar una tabla comparativa lado a lado.

Finalmente, las últimas celdas integran la interfaz de usuario: `definir_sistema()` solicita todos los parámetros físicos al usuario apoyándose en `validacion_entradas()` y los empaqueta en un diccionario. `menu_principal()` mantiene un bucle interactivo `while True` con 7 opciones para configurar, simular, consultar tablas, revisar alertas o comparar escenarios, y, la última celda ejecuta `menu_principal()` para iniciar el programa.

### Ejemplo de Ejecución y Validación de Errores

Durante las pruebas del sistema se verificó tanto el cálculo matemático como el manejo de errores ante entradas inválidas del usuario:
• Validación de fracciones molares: Si el usuario ingresa fracciones que suman 0.500, el sistema muestra alerta y solicita nuevamente los datos hasta completar 1.0.
• Validación de compresión: Si se ingresa un volumen final mayor al inicial (16 m³ > 12 m³), el sistema rechaza el dato y pide un valor válido.

### Caso de Prueba Ejecutado

* **Entradas:** Mezcla de 2 gases (14 g totales: 40% de 15 g/mol y 60% de 12 g/mol), *T* = 382 K, *A* = 21 m², compresión de 12 m³ a 4 m³ en 4 pasos, η = 1.0 y *t* = 14 s.

**Simulación paso a paso:**

| Paso | Volumen (m³) | Presión (Pa) | Fuerza (N) |
| :---: | :---: | :---: | :---: |
| 1 | 12.0000 | 280.70 | 5894.75 |
| 2 | 10.0000 | 336.84 | 7073.70 |
| 3 | 8.0000 | 421.05 | 8842.13 |
| 4 | 6.0000 | 561.40 | 11789.50 |

**Resumen de resultados:**

| Indicador | Valor |
| :--- | :--- |
| Moles totales de gas (*n*) | 1.0606 mol |
| Carrera del pistón | 0.3810 m |
| Trabajo del pistón (*W*) | 3200.01 J |
| Energía entregada por motor | 3200.01 J |
| Potencia promedio del motor | 228.57 W |


Usa el código con precaución.

Requisitos y Cómo Ejecutarlo

• Lenguaje: Python 

Usa el código con precaución.
2. Abre el archivo .ipynb en Google Colab, Jupyter Notebook o VS Code.
3. Ejecuta las celdas en orden secuencial de arriba hacia abajo (Entorno de ejecución > Ejecutar todas) e ingresa los valores solicitados por consola.

## Declaración de Uso de Inteligencia Artificial

En cumplimiento con las buenas prácticas académicas y de transparencia de la Universidad Nacional de Colombia:
- Documentación: Se utilizó inteligencia artificial como herramienta de apoyo para estructurar y redactar este archivo README.md.
- Desarrollo y depuración: Se empleó IA de manera puntual durante la programación para recibir explicaciones conceptuales sobre el funcionamiento de las estructuras de control (while y for) y para identificar y corregir errores específicos en el código.
