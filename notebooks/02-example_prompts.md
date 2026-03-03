# Ejemplos de prompts

# Instrucciones
Un prompt es una instrucción o conjunto de indicaciones que se le da a una inteligencia artificial para que genere una respuesta o realice una tarea específica.
Sirve para guiar al modelo y obtener resultados precisos y útiles.

**Estructura de un prompt**
+ Contexto: explica la situación o rol.
+ Objetivo: indica qué se quiere lograr.
+ Formato o tareas: detalla los pasos a seguir.
+ Restricciones: aclara los límites o condiciones de la respuesta.

## 1. Historial de consultas
Guardar un registro de las secciones consultadas por el usuario para poder analizar qué temas son más revisados.
```
Asume el rol de un desarrollador junior que trabaja en la documentación interactiva.
Tienes un programa en Python (programa.py) que muestra menús y textos desde un módulo documentacion.py.

Necesitas agregar una función que registre las secciones que el usuario consulta, para luego analizar qué temas son más revisados.

Crea un script en Python que:
1.Guarde en un archivo .txt (por ejemplo, log_consultas.txt) la opción seleccionada por el usuario cada vez que navega por el menú.
2.Incluya la fecha y hora de cada consulta.
3.Evite registrar la opción “Salir”.
4.Permita seguir usando el menú normalmente.
5.Mantenga el código simple, con comentarios y estilo educativo.

Usa Python estándar (sin librerías externas).
Mantén el enfoque en la lógica de registro, no en análisis estadístico.
```
## 2. Resumen de la documentación
Agregar un modo “resumen rápido” que muestre solo los puntos clave de cada sección.
```
Asume el rol de un desarrollador junior mejorando un programa en Python que muestra documentación desde documentacion.py.
Agrega una función que permita al usuario ver un resumen rápido de cada sección con solo los puntos clave.

Crea un script en Python que:
1.Agregue una nueva opción en el menú llamada “Resumen rápido”.
2.Muestre solo una versión abreviada de cada texto del diccionario documentacion.
3.Permita volver al menú principal después de mostrar el resumen.
4.Mantenga el estilo simple y educativo, con comentarios.

Usa solo Python estándar, sin librerías externas.
```
## 3. Interfaz más amigable
Colores o separadores en la terminal para diferenciar títulos, subtítulos y texto normal.
```
Asume el rol de un desarrollador junior que mejora un programa en Python que muestra documentación desde documentacion.py.
El objetivo es hacer la interfaz más clara y agradable para el usuario usando colores o separadores visuales en la terminal.

Crea un script en Python que:
1.Aplique colores o estilos distintos para títulos, subtítulos y texto normal.
2.Use una librería ligera como colorama (o rich si se desea más formato).
3.Incluya separadores o líneas para estructurar la salida.
4.Mantenga la funcionalidad del menú sin cambios.
5.Agregue comentarios para facilitar la comprensión.

Usa solo dependencias mínimas y conserva un estilo educativo.
```
## 5. Exportar todo el contenido
Generar un archivo completo con toda la documentación en .txt o .md para poder consultarlo fuera del programa.
```
Asume el rol de un desarrollador junior que mejora un programa en Python que muestra documentación desde documentacion.py.
El objetivo es permitir al usuario exportar todo el contenido de la documentación a un archivo externo (.txt o .md) para su consulta fuera del programa.

Crea un script en Python que:
1.Agregue una nueva opción en el menú llamada “Exportar toda la documentación”.
2.Combine todos los textos del diccionario documentacion en un solo archivo.
3.Permita elegir el formato de salida: .txt o .md.
4.Guarde el archivo en el directorio actual con nombre y fecha automáticos.
5.Muestre un mensaje confirmando la exportación.

Usa solo librerías estándar (os, datetime) y mantén un estilo claro y comentado.
```
## 6. Integración futura con análisis de datos
Permitir que, al seleccionar una sección, se puedan mostrar ejemplos de datos simulados o visualizaciones simples, para acercar la documentación a la práctica.
```
Asume el rol de un analista de datos junior en una empresa de retail. 
Tienes 4 archivos Excel con datos de ventas y necesitas responder:
¿Qué clientes compran más de una vez y por qué?

Crea un script en Python que:
1. Cargue los datos desde data/raw/
2. Calcule cuántas veces compró cada cliente
3. Identifique qué productos, ciudades y medios de pago prefieren los recurrentes
4. Muestre un menú interactivo para explorar los resultados
5. Exporte las métricas a CSV

Usa pandas, mantén el código simple.
```
