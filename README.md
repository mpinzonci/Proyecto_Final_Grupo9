# Proyecto_Final_Grupo9
 Grupo 9: Gas ideal en un cilindro con pistón
Simulación de Compresión Lenta de un Gas Ideal en un Cilindro con Pistón

Integrantes y Roles

• Juan José Patiño Benevides (Mecánica): Modelado de la geometría del cilindro, cálculo de presión instantánea, fuerza sobre el pistón (F = PA), carrera total y trabajo mecánico (W).
• María Lucía Pinzón Cifuentes (Mecánica): Cálculo de la energía entregada por el motor (\(E_{\text{motor}} = W/\eta\)) y potencia promedio durante la compresión.
• Diego Alexander Ruiz Caballero (Química): Cálculo de la masa molar promedio de mezclas gaseosas, validación de fracciones molares y cantidad de sustancia (n).

Modelo Físico y Químico

El programa trabaja estrictamente en unidades del Sistema Internacional (SI) con \(R = 8.314\text{ J/(mol}\cdot\text{K)}\):

Módulo	Concepto	Ecuación
Química
	Masa molar promedio	\(M_{\text{mezcla}} = \sum_{i=1}^{k} y_i \cdot M_i \quad \text{con} \quad \sum y_i = 1\)
Química
	Moles totales	\(n = \frac{m_{\text{total}}}{M_{\text{mezcla}}}\)
Mecánica I
	Carrera del pistón	\(L = \frac{V_{\text{inicial}} - V_{\text{final}}}{A}\)
Mecánica I
	Presión y Fuerza por paso	\(P = \frac{nRT}{V} \quad ; \quad F = P \cdot A\)
Mecánica I
	Trabajo acumulado	\(W = \sum P \cdot \Delta V\)
Mecánica II
	Energía y Potencia del motor	\(E_{\text{motor}} = \frac{W}{\eta} \quad ; \quad P_{\text{motor}} = \frac{E_{\text{motor}}}{t}\)


Estructura del Cuaderno (Entrega Final)

El proyecto está dividido en 4 secciones secuenciales e interactivas:
1. Módulo de Química (Mezcla de Gases): Solicita el número de gases, la masa total y las fracciones molares. Incluye un bucle while que impide avanzar si \(\sum y_i \neq 1.0\).
2. Módulo de Mecánica I (Cilindro y Trabajo): Valida que el proceso sea una compresión real (\(0 < V_{\text{final}} < V_{\text{inicial}}\)) y ejecuta un ciclo for de N pasos mostrando la evolución de volumen, presión y fuerza.
3. Módulo de Mecánica II (Motor y Eficiencia): Valida que la eficiencia esté en el rango \(\eta \in (0, 1]\) y calcula el consumo energético y la potencia requerida.
4. Consolidación y Resumen: Despliega una tabla final con los indicadores globales de la simulación.

Ejemplo de Ejecución y Validación de Errores

Durante las pruebas del sistema se verificó tanto el cálculo matemático como el manejo de errores ante entradas inválidas del usuario:
• Validación de fracciones molares: Si el usuario ingresa fracciones que suman 0.500, el sistema muestra alerta y solicita nuevamente los datos hasta completar 1.0.
• Validación de compresión: Si se ingresa un volumen final mayor al inicial (16 m³ > 12 m³), el sistema rechaza el dato y pide un valor válido.

Caso de Prueba Ejecutado

• Entradas: Mezcla de 2 gases (14 g totales: 40% de 15 g/mol y 60% de 12 g/mol), T = 382 K, A = 21 m², compresión de 12 m³ a 4 m³ en 4 pasos, η = 1.0 y t = 14 s.
Salida generada en consola:
text
--- SIMULACIÓN PASO A PASO ---
Paso 1: V = 12.0000 m^3 | P = 280.70 Pa | F = 5894.75 N
Paso 2: V = 10.0000 m^3 | P = 336.84 Pa | F = 7073.70 N
Paso 3: V = 8.0000 m^3 | P = 421.05 Pa | F = 8842.13 N
Paso 4: V = 6.0000 m^3 | P = 561.40 Pa | F = 11789.50 N

==============================================
             RESUMEN DE RESULTADOS            
==============================================
Moles totales de gas (n):       1.0606 mol
Carrera del pistón:             0.3810 m
Trabajo del pistón (W):         3200.01 J
Energía entregada por motor:    3200.01 J
Potencia promedio del motor:    228.57 W
==============================================
Usa el código con precaución.

Requisitos y Cómo Ejecutarlo

• Lenguaje: Python 3.10+
• Dependencias: Ninguna librería externa requerida (usa funciones nativas de Python).

Pasos

1. Clona este repositorio:bash
git clone https://github.com/tu-usuario/nombre-del-repositorio.git
Usa el código con precaución.
2. Abre el archivo .ipynb en Google Colab, Jupyter Notebook o VS Code.
3. Ejecuta las celdas en orden secuencial de arriba hacia abajo (Entorno de ejecución > Ejecutar todas) e ingresa los valores solicitados por consola.

Declaración de Uso de Inteligencia Artificial

En cumplimiento con las buenas prácticas académicas y de transparencia de la Universidad Nacional de Colombia:
• Documentación: Se utilizó inteligencia artificial como herramienta de apoyo para estructurar y redactar este archivo README.md.
• Desarrollo y depuración: Se empleó IA de manera puntual durante la programación para recibir explicaciones conceptuales sobre el funcionamiento de las estructuras de control (while y for) y para identificar y corregir errores específicos en el código.
