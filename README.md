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
| **Química** | Moles de cada gas | *n*<sub>*i*</sub> = *m*<sub>*i*</sub> / *M*<sub>*i*</sub> |
| **Química** | Moles totales y fracciones | *n*<sub>total</sub> = *n*<sub>1</sub> + *n*<sub>2</sub> &nbsp;&nbsp;;&nbsp;&nbsp; *x*<sub>*i*</sub> = *n*<sub>*i*</sub> / *n*<sub>total</sub>|
| **Mecánica I** | Geometría del cilindro | *A* = &pi;*r*<sup>2</sup> &nbsp;&nbsp;;&nbsp;&nbsp; *V* = *A* &middot; *L*|
| **Mecánica I** | Carrera del pistón | *L* = (*V*<sub>inicial</sub> − *V*<sub>final</sub>) / *A* |
| **Mecánica I** | Presión y Fuerza por paso | *P* = (*nRT*) / *V* &nbsp;&nbsp;;&nbsp;&nbsp; *F* = *P* · *A* |
| **Mecánica I** | Trabajo acumulado | *W* = ∑ *P* · Δ*V* |
| **Mecánica II** | Energía y Potencia del motor | *E*<sub>motor</sub> = *W* / η &nbsp;&nbsp;;&nbsp;&nbsp; *P*<sub>motor</sub> = *E*<sub>motor</sub> / *t* |

**Relación entre las ecuaciones y el código:**

Cada una de las ecuaciones cumple un papel dentro del código. 
1. En el primer paso de la simulación: A partir de las masas totales y las masas molares se obtienen los moles totales (*n*) de los gases, estos son una constante durante la totalidad de la simulación. Por otro lado, las fórmulas de la geometría del cilindro se usan para calcular el área transversal (*A*) y el volumen (*V*).
2. Pasos de la compresión: En cada iteración del ciclo `while`, el pistón avanza una distancia, reduciendo la longitud *L* y el volumen *V*. Ese nuevo volumen entra en la ley de gases ideales (*P = nRT/V*) para calcular la nueva presión instantánea.
3. Esfuerzo y trabajo: Con la presión y el área se calcula la fuerza sobre el pistón (*F* = *P* &middot; *A*) y el trabajo mecánico realizado en ese tramo (&Delta;*W* = *P* &middot; &Delta;*V*), que se acumula paso a paso.
4. Especificaciones del motor: El trabajo mecánico se divide entre la eficiencia (*&eta;*) para hallar la energía real del motor y la potencia promedio requerida.
5. Control de seguridad: Adicionalmente, luego de cada paso se compara la presión *P* y la fuerza *F* contra los umbrales permitidos(que se establecieron previamente). En caso de que alguno de estos dos factores sea mayor al límite, la simulación se detiene por seguridad.

El siguiente diagrama de flujo ejemplifica como es el orden del código/simulación: 
```mermaid
flowchart TD
    A(["<b>Datos de entrada</b><br/>masas, <i>M</i>, <i>r</i>, <i>L</i>, <i>T</i>, η"]) --> B["<b>Química</b><br/>calcular_moles_mezcla → <i>n</i>"]
    A --> C["<b>Geometría</b><br/>calcular_geometria_cilindro → <i>A</i>, <i>V</i>"]
    
    B --> D{"<b>Ciclo while</b><br/>¿paso &lt; max y <i>L</i> &gt; <i>L</i><sub>final</sub>?"}
    C --> D
    
    D -- "Sí" --> E["<b>Avance Δ<i>x</i></b><br/>Nuevo <i>V</i>"]
    E --> F["<b>Gas Ideal</b><br/>calcular_presion → <i>P</i> = <i>nRT</i> / <i>V</i>"]
    F --> G["<b>Pistón</b><br/>calcular_trabajo_paso → <i>F</i> = <i>P</i>·<i>A</i>, <i>W</i> = <i>P</i>·Δ<i>V</i>"]
    G --> H["<b>Motor</b><br/>calcular_motor → <i>E</i> = <i>W</i> / η, Pot = <i>E</i> / <i>t</i>"]
    
    H --> I{"<b>evaluar_alerta</b><br/>¿<i>P</i> o <i>F</i> &gt; límite?"}
    I -- "Alerta" --> J["<b>Parada de seguridad</b>"]
    J --> K(["<b>Fin</b><br/>Tabla, Resumen y Comparación"])
    I -- "OK" --> D
    D -- "No: límite de pasos o L_final" --> K

    classDef inicioFin fill:#e3f2fd,stroke:#1565c0,stroke-width:2px,color:#0d47a1
    classDef proceso fill:#f8f9fa,stroke:#6c757d,stroke-width:1.5px,color:#212529
    classDef decision fill:#fff8e1,stroke:#f57f17,stroke-width:2px,color:#e65100
    classDef alerta fill:#ffebee,stroke:#c62828,stroke-width:2px,color:#b71c1c

    class A,K inicioFin
    class B,C,E,F,G,H proceso
    class D,I decision
    class J alerta
```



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

El rol de cada función y como cada función se conecta con las demás(en orden) se resume en la siguiente tabla: 


| Categoría | Función | Qué hace | Se conecta con |
| :--- | :--- | :--- | :--- |
| **Física y Química** | `calcular_geometria_cilindro` | Calcula área transversal y volumen. | Llamada por `definir_sistema` y `simular_sistema`. |
| **Física y Química** | `calcular_carrera` | Calcula el desplazamiento total (*L*<sub>*i*</sub> - *L*<sub>*f*</sub>). | Llamada por `definir_sistema`. |
| **Física y Química** | `calcular_moles_mezcla` | Calcula *n* total y fracciones molares. | Llamada por `definir_sistema`. |
| **Física y Química** | `calcular_presion` | Aplica *P = nRT / V*. | Llamada por `simular_sistema`. |
| **Física y Química** | `calcular_trabajo_paso` | Calcula *F*, &Delta;*V* y *W* del paso. | Llamada por `simular_sistema`. |
| **Física y Química** | `calcular_motor` | Calcula energía y potencia con eficiencia. | Llamada por `simular_sistema`. |
| **Control y Validación** | `validacion_entradas` | Valida que el texto sea número y esté en rango. | Llamada por `definir_sistema` y `menu_principal`. |
| **Control y Validación** | `evaluar_alerta` | Evalúa límites de presión y fuerza (`if/elif/else`). | Llamada por `simular_sistema`. |
| **Simulación** | `simular_sistema` | Ejecuta el ciclo `while` y guarda el `historial`. | Orquesta las funciones de cálculo y `evaluar_alerta`. |
| **Interfaz y Reportes** | `definir_sistema` | Pide parámetros y arma el diccionario inicial. | Usa `validacion_entradas` y entrega datos a `simular_sistema`. |
| **Interfaz y Reportes** | `mostrar_tabla` / `mostrar_resumen` | Imprimen tabla cada *N* pasos y estadísticos (`for`). | Reciben el resultado de `simular_sistema`. |
| **Interfaz y Reportes** | `comparar_escenarios` | Compara dos simulaciones guardadas. | Llamada por `menu_principal`. |
| **Interfaz y Reportes** | `menu_principal` | Ciclo principal interactivo de 7 opciones. | Conecta todo el flujo del usuario. |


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
- Documentación: Se utilizó inteligencia artificial como herramienta de apoyo para estructurar y redactar este archivo README.md, incluyendo el diagrama de flujo en Mermaid.
- Desarrollo y depuración: Se empleó IA de manera puntual durante la programación para recibir explicaciones conceptuales sobre el funcionamiento de las estructuras de control (while y for) y para identificar y corregir errores específicos en el código.
