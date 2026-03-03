# Documentación
Primera demo: asincrónica
## 1. Tema, problema y solución

**Tema:** Fidelización y aumento de frecuencia de compra en Tienda Aurelio.

**Problema:** En tienda Aurelio se observa que muchos clientes compran solo una vez y no regresan.
Actualmente, no se dispone de una herramienta que permita entender qué motiva a los clientes a volver a comprar, ni se realiza un seguimiento detallado de los hábitos de consumo.
Esto limita la posibilidad de implementar estrategias efectivas de fidelización o promociones personalizadas, lo que podría impactar en la rentabilidad del negocio.

**Solución:** Desarrollar una herramienta de análisis comercial que ayude al negocio a conocer mejor a sus clientes y optimizar sus estrategias de venta. El sistema permitirá:

+ Identificar qué tipos de clientes son más recurrentes.
+ Detectar patrones de compra según producto, medio de pago o ubicación.
+ Usar esa información para diseñar campañas de retención y promociones dirigidas.

A mediano plazo, esta solución permitirá a Tienda Aurelio fortalecer la relación con sus clientes y aumentar su frecuencia de compra, apoyándose en información clara y confiable.

## 2. Dataset de referencia: fuente, definición, estructura, tipos y escala de medición

**Fuente:** Datos generados con fines educativos.
El conjunto simula la actividad comercial de Tienda Aurelio, incluyendo información ficticia, productos, ventas y detalles de ventas.

**Definición:** Base de datos que representa la operatoria de una tienda minorista. Contiene:
+ Clientes: información básica de registro.
+ Productos: catálogo con precios y categorías.
+ Ventas: operaciones realizadas con fecha, medio de pago y cliente asociado.
+ Detalles de ventas: lista de productos incluidos en cada operación.

**Productos (producto.csv)- ~100 filas**

| Campo             | Tipo   | Escala   |
|-------------------|--------|----------|
| id_producto       | int    | Nominal  |
| nombre_producto   | str    | Nominal  |
| categoria         | str    | Nominal  |
| precio_unitario   | float  | Razon    |

**Clientes (clientes.csv)- ~100 filas**

| Campo             | Tipo  | Escala   |
|-------------------|-------|----------|
| id_cliente        | int   | Nominal  |
| nombre_cliente    | str   | Nominal  |
| email             | str   | Nominal  |
| ciudad            | str   | Nominal  |
| fecha_alta        | date  | Intervalo|

***Ventas (ventas.csv)- ~120 filas**

| Campo             | Tipo  | Escala   |
|-------------------|-------|----------|
| id_venta          | int   | Nominal  |
| fecha             | date  | Intervalo|
| id_cliente        | str   | Nominal  |
| email             | str   | Nominal  |
| medio_pago        | str   | Nominal  |

**Detalle_Ventas (detalle_ventas.csv) — ~300 filas**
| Campo             | Tipo | Escala    | 
|-------------------|------|-----------| 
| id_venta          | int  | Nominal   | 
| id_producto       | int  | Nominal   | 
| nombre_producto   | str  | Nominal   | 
| cantidad          | int  | Razón     | 
| precio_unitario   | int  | Razón     | 
| importe           | int  | Razón     |

**Escalas de medición**

+ Nominal: categorías sin orden

ejemplo:id_producto, nombre_producto, categoria, id_cliente, nombre_cliente, email, ciudad, id_venta, medio_pago.

+ Intervalo: valores con diferencias medible, sin cero absoluto.

ejemplo: fecha, fecha_alta.

+ Razón: valores numéricos con cero absoluto.

ejemplo: precio_unitario, cantidad, importe.

## 3. Información, pasos, pseudocódigo y diagrama del programa (Sprint 1)

En esta etapa, el programa actúa como un visor interactivo de documentación, permitiendo al usuario acceder de manera sencilla y rápida a la información esencial del proyecto directamente desde la terminal.
A través de un menú de opciones, el sistema organiza los distintos apartados -como el tema y la problemática abordada, los datos de referencia, la estructura de tablas o las sugerencias de mejora - y muestra el contenido correspondiente según la elección del usuario.
Este enfoque facilita la consulta ordenada del material y ofrece experiencia más dinámica e intuitiva para revisar la documentación.

### 3.1. Contenidos accesibles desde el menú

1. **Tema, problema y solución**
2. **Dataset de referencia.** Resumen de fuente y definición.
3. **Estructura por tabla.** Columnas, tipo y escala de medición.
4. **Escalas de medición.** Descripción y ejemplos.
5. **Pseudocódigo.**
6. **Sugerencias y mejoras con Copilot**
7. **Salir**

### 3.2. Pasos

1. Cargar en memoria los textos de esta documentación (documentacion.py).
2. Ejecutar el programa visor_interactivo.py.
3. El programa importa automáticamente un módulo llamado documentacion.py, que contiene un diccionario con los textos que se mostrarán en cada opción del menú.
4. Leer las opciones disponibles en pantalla que corresponde al menú y elegir el número correspondiente a la sección que se desea consultar.
5. Escribir el número elegido y presionar Enter.
6. Leer el contenido mostrado en pantalla correspondiente a la opción seleccionada.
7. Cuando el programa pregunte “¿Volver al menú?”, escribir S (Si) para regresar al menú o cualquier tecla para salir del programa.
8. Si se elige s, volverá a mostrarse el menú para seleccionar otra opción.
9. Si se elige presionar cualquier letra o se selecciona la opción 14. Salir, el programa mostrará un mensaje de despedida.
10. El programa se cerrará automáticamente.

### 3.3. Pseudocódigo

```text
INICIO

IMPORTAR el diccionario "documentacion" desde el módulo "documentacion.py"
DEFINIR opciones como diccionario {
                                 "1":"tema", 
                                 "2":"dataset", 
                                 "3":"estructura", 
                                 "4":"escala", 
                                 "5":"pseudocódigo", 
                                 "6":"sugerencias"
                                 "7": "limpieza_y_preparacion_de_la_base_de_datos",
                                 "8": "estadistica_descriptiva",
                                 "9": "identificacion_del_tipo_de_distribucion_de_variables",
                                 "10": "analisis_de_correlaciones_entre_variables_principales",
                                 "11": "deteccion_de_outliers",
                                 "12": "graficos",
                                 "13": "interpretacion_de_resultados"}

DEFINIR función mostrar_menu:
    MOSTRAR "Menú de opciones:"
    MOSTRAR "1. Tema, problema y solución"
    MOSTRAR "2. Dataset de referencia"
    MOSTRAR "3. Estructura por tabla"
    MOSTRAR "4. Escalas de medición"
    MOSTRAR "5. Pseudocódigo"
    MOSTRAR "6. Sugerencias y mejoras con Copilot"
    MOSTRAR "7. Limpieza y preparacion de la base de datos"
    MOSTRAR "8. Estadistica descriptiva"
    MOSTRAR "9. Identificacion del tipo de distribucion de variables"
    MOSTRAR "10. Analisis de correlaciones entre variables principales"
    MOSTRAR "11. Deteccion de outliers"
    MOSTRAR "12. Graficos"
    MOSTRAR "13. Interpretacion de resultados"
    MOSTRAR "14. Salir"
FIN FUNCIÓN

DEFINIR función principal main:
    MIENTRAS SEA VERDADERO HACER:
        LLAMAR a mostrar_menu()

        LEER la opción ingresada por el usuario y guardarla en "opcion"

        SI opcion está en opciones ENTONCES
            MOSTRAR contenido correspondiente en documentacion documentacion[opciones[opcion]]

            MOSTRAR "¿Volver al menu? Presion S para regresar, cualquier tecla para salir" 
            LEER la opcion y guardarla en "regresar al menu"
            SI la variable regresar_al_menu es distinta de S ENTONCES
                MOSTRAR "Salir del programa"
                SALIR del bucle

        SINO SI opcion = "14" ENTONCES
            MOSTRAR "Saliendo del programa"
            SALIR del bucle 
        SINO
            MOSTRAR "Opción no válida"
    HASTA QUE se salga del bucle
FIN

SI este archivo se ejecuta:
    LLAMAR a main()
FIN
```
### 3.4. Diagrama de flujo: en carpeta
## 4. Sugerencias y mejorar aplicada con Copilot
1. Historial de consultas: Guardar un registro de las secciones consultadas por el usuario para poder analizar qué temas son más revisados.

2. Resumen de la documentación: Agregar un modo “resumen rápido” que muestre solo los puntos clave de cada sección.

3. Interfaz más amigable: Colores o separadores en la terminal para diferenciar títulos, subtítulos y texto normal.

5. Exportar todo el contenido: Generar un archivo completo con toda la documentación en .txt o .md para poder consultarlo fuera del programa.

6. Integración futura con análisis de datos: Permitir que, al seleccionar una sección, se puedan mostrar ejemplos de datos simulados o visualizaciones simples, para acercar la documentación a la práctica.
## 5. Limpieza y preparación de la base de datos
### 5.1. Preparación del entorno
Se importan las librerías.
```python
#importamos libreria
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
```
### 5.2. Carga de datos
Cargamos los archivos cada uno a un DataFrame
```python
#cargamos los archivos excel
clientes = pd.read_excel('data/raw/clientes.xlsx')
productos = pd.read_excel('data/raw/productos.xlsx')
ventas = pd.read_excel('data/raw/ventas.xlsx')
detalle_ventas = pd.read_excel('data/raw/detalle_ventas.xlsx')
```
### 5.3. Inspección inicial
Examinamos sus estructuras
```python
# Agrupamos los DataFrames en un diccionario para facilitar su manejo
dataframes = {
    "Clientes": clientes,
    "Productos": productos,
    "Ventas": ventas,
    "Detalle Ventas": detalle_ventas
}
```
```python
# Mostramos las dimensiones de los dataframes
for nombre, df in dataframes.items():
    print(f"Dimensiones de {nombre}: {df.shape}")
```
```python
# Inspeccionamos la información general de cada dataframe
for nombre, df in dataframes.items():
    print(f"\n- Información general - {nombre.upper()}:")
    display(df.info())
```
```python
# Inspeccionamos los tipos de datos
for nombre, df in dataframes.items():
    print(f"\n- Tipos de datos - {nombre.upper()}:")
    display(df.dtypes)
```
```python
# Inspeccionamos las primeras filas de cada dataframe
for nombre, df in dataframes.items():
    print(f"\n- Primeras filas - {nombre.upper()}:\n")
    display(df.head())
```
### 5.4. Observaciones generales I
- Los nombres de las columnas siguen una estructura clara (snake_case) y son descriptivos.
- Todas las tablas presentan la cantidad esperada de registros.
- Se identificó una pequeña **redundancia de datos** en la tabla VENTAS (nombre y correo del cliente ya se encuentran en CLIENTES).
- Se recomienda **uniformar los nombres de columnas** entre tablas y **ajustar tipos de datos** para optimizar memoria y análisis.
### 5.5. Acciones sugeridas I
1. Convertir columnas **precio_unitario** a tipo `float` de la tabla `PRODUCTOS`.
```python
# Convertir la columna precio_unitario a tipo float
productos['precio_unitario'] = productos['precio_unitario'].astype(float)
```
2. Recategoridar la columna **categoria** por mala categorización del producto de la tabla `PRODUCTOS`.
```python
# Función para clasificar
def clasificar_producto(nombre):
    limpieza = ['lavandina', 
                'jabón', 
                'shampoo',
                'papel higiénico', 
                'servilletas', 
                'desodorante',
                'crema Dental',
                'cepillo de Dientes', 
                'hilo dental', 
                'mascarilla capilar',
                'suavizante',
                'limpiavidrios', 
                'esponjas', 
                'trapo de piso']
    nombre_lower = nombre.lower()
    if any(palabra in nombre_lower for palabra in limpieza):
        return 'Limpieza'
    else:
        return 'Alimentos'

# Aplicamos la función
productos['categoria_nueva'] = productos['nombre_producto'].apply(clasificar_producto)
```
3. Eliminar la columna **nombre_producto**, y mantener solo **id_producto** de la tabla `DETALLE_VENTAS`.
```python
# Eliminar la columna nombre_producto de detalle_ventas
detalle_ventas = detalle_ventas.drop(columns=['nombre_producto'])
```
4. Verificar que la columna **importe** sea consistente con `cantidad * precio_unitario` de la tabla `DETALLE_VENTAS`.
```python
# Verificar que la columna importe sea consistente con cantidad * precio_unitario
detalle_ventas['importe_calculado'] = detalle_ventas['cantidad'] * detalle_ventas['precio_unitario'] 
inconsistencias = detalle_ventas[detalle_ventas['importe'] != detalle_ventas['importe_calculado']]

# Mostramos las inconsistencias encontradas
inconsistencias.empty
```
```python
# Eliminamos la columna temporal usada para la verificación
detalle_ventas.drop(columns=['importe_calculado'], inplace=True)
```
5. Convertir columnas **precio_unitario** e **importe** a tipo `float` de la tabla `DETALLE_VENTAS`.
```python
# Convertir la columna precio_unitario e importe a tipo float
detalle_ventas['precio_unitario'] = detalle_ventas['precio_unitario'].astype(float)
detalle_ventas['importe'] = detalle_ventas['importe'].astype(float)
```
6. Se detecta **redundancia** de las columnas **nombre_cliente** y **email**, ya presentes en la tabla `VENTAS` y `CLIENTES`. Se recomienda mantener solo el campo **id_cliente**.
```python
# Eliminar la columna nombre_cliente y email de ventas
ventas = ventas.drop(columns=['nombre_cliente', 'email'])
```
7. Asegurar la integridad referencia entre las tablas mediante las claves `id_cliente`, `id_producto`e `id_venta`.
```python
# Verificar que todos los id_cliente en VENTAS existan en CLIENTES
clientes_validos = ventas['id_cliente'].isin(clientes['id_cliente']).all()

# Verificar que todos los id_venta en DETALLE_VENTAS existan en VENTAS
ventas_validas = detalle_ventas['id_venta'].isin(ventas['id_venta']).all()

# Verificar que todos los id_producto en DETALLE_VENTAS existan en PRODUCTOS
productos_validos = detalle_ventas['id_producto'].isin(productos['id_producto']).all()

print(f"Clientes válidos: {clientes_validos}")
print(f"Ventas válidas: {ventas_validas}")
print(f"Productos válidos: {productos_validos}")
```
### 5.6. Integración de datos
Integramos los DataFrame
```python
# Integración de datos: Unir los DataFrames en uno solo final
df = (detalle_ventas
    .merge(ventas, on='id_venta', how='left')
    .merge(clientes, on='id_cliente', how='left')
    .merge(productos, on='id_producto', how='left'))
```
### 5.7. Observaciones generales II
1. Aparecen dos columnas de precio, ambas son de tipo `float`, lo cual conviene conservar solo una.
+ `precio_unitario_x`-> viene de `DETALLE_VENTAS`
+ `precio_unitario_y`-> viene de `PRODUCTOS`
2. Aparecen dos columnas de **categoría** y **categoria_nueva** que viene de la recategorización que realizamos por error al registrar los datos de la tabla `PRODUCTOS`.
3. Se observan los demas campos correctamente.
### 5.8. Acciones sugeridas II
1. Las columnas `precio_unitario_x` y `precio_unitario_y` antes de eliminar una de las columnas, debemos verificar si los valores coiniciden.
```python
# Verificamos si precio_unitario_x y precio_unitario_y son iguales
(df["precio_unitario_x"] == df["precio_unitario_y"]).all()
```
2. Eliminar la columna `precio_unitario_y` si coinciden en sus datos con la columna `precio_unitario_x` y renombrar la columna por `precio_unitario`.
```python
# Eliminamos la columna precio_unitario_y y renombramos precio_unitario_x
df = df.drop(columns=["precio_unitario_y"])
df = df.rename(columns={"precio_unitario_x": "precio_unitario"})
```
3. Eliminar el campo `categoria` y conservar la columna `categoría_nueva` y renombrar el campo `categoria_nueva` como `categoria`.
```python
# Eliminamos la columna categoria y renombramos categoria_nueva
df = df.drop(columns=["categoria"])
df = df.rename(columns={"categoria_nueva": "categoria"})
```
4. Reordenamiento de columnas.
```python
# Reordenamos las columnas para mayor claridad
columnas = ["id_venta", 
            "fecha", 
            "id_cliente", 
            "nombre_cliente", 
            "email",
            "ciudad", 
            "medio_pago", 
            "id_producto", 
            "nombre_producto", 
            "categoria",
            "cantidad", 
            "precio_unitario", 
            "importe", 
            "fecha_alta"]

df = df[columnas]
```
### 5.9. Base de dato interim
```python
# Creamos la base de datos unida como archivo cvs
df_raw = df.copy()
df_raw.to_csv('data/interim/bd_unida.csv', index=False)
```
### 5.10 Feature Engineering
Creamos nuevas columnas o atributos que aporten valor al análisis
````python
# Leemos el archivo bd_unida que creamos en el paso anterior 
df_interim = pd.read_csv('data/interim/bd_unida.csv', sep=',')

# Copia de seguridad antes de modificaciones
df = df_interim.copy()
````
1. Variables temporales
```python
# Conversión de fechas
df['fecha']=pd.to_datetime(df['fecha'])

# Variables temporales a partir de 'fecha'
df["anio"] = df["fecha"].dt.year
df["mes"] = df["fecha"].dt.month
df['nombre_mes'] = df['fecha'].dt.month_name()
df['dia_semana'] = df['fecha'].dt.day_name()
```
2. Variables categoricas nuevas
````python
# Clasificación de medios de pago
df["tipo_pago"] = df["medio_pago"].apply(
    lambda x: "Digital" if x in ["qr", "transferencia", "tarjeta"] else "Efectivo"
)
````
3. Variables de codificación
```python
# Encodar ciudad
map_ciudad = {
    "Alta Gracia": 1,
    "Carlos Paz": 2,
    "Cordoba": 3,
    "Mendiolaza": 4,
    "Rio Cuarto": 5,
    "Villa Maria": 6,
}
df['cod_ciudad'] = df['ciudad'].map(map_ciudad)

# Encodar medios de pago
map_medio_pago = {
    "efectivo": 1,
    "qr": 2,
    "tarjeta": 3,
    "transferencia": 4,
}
df["cod_medio_pago"] = df["medio_pago"].map(map_medio_pago)

# Encodar categorías
map_categoria = {
    "Alimentos": 1,
    "Limpieza": 2,
}
df["cod_categoria"] = df["categoria"].map(map_categoria)

# Verificamos
display(df[["ciudad", "cod_ciudad"]].drop_duplicates().sort_values("cod_ciudad"))
display(df[["medio_pago", "cod_medio_pago"]].drop_duplicates().sort_values("cod_medio_pago"))
display(df[["categoria", "cod_categoria"]].drop_duplicates().sort_values("cod_categoria"))
```
### 5.11. Guardar datos limpios
````python
df_interim = df.copy()
df_interim.to_csv('data/processed/bd_final.csv', index=False)
````
## 6. Estadísticas descriptivas
Columnas a analizar: 'fecha','mes','nombre_mes','dia_semana','categoria','cantidad','precio_unitario','importe','medio_pago','tipo_pago','ciudad'

```python
# Filtrado de columnas relevantes
cols_seleccionadas = [
    'fecha', 
    'mes', 
    'nombre_mes', 
    'dia_semana',
    'categoria',
    'cantidad', 
    'precio_unitario',
    'importe',
    'medio_pago',
    'tipo_pago', 
    'ciudad',
]
df_eda = df[cols_seleccionadas].copy()
```
### 6.1. Variables numéricas
|                   | count | mean       | min        |25%        |50%        |75%        |max        |std        |
|-------------------|-------|------------|------------|-----------|-----------|-----------|-----------|-----------|
| fecha             | 343   | 2024-03-30 | 2024-02-02 |2024-02-10 |2024-03-26 |2024-05-21 |2024-06-28 |NaN        |
| mes               | 343   | 3.457726   | 1          |2          |3          |5          |6          |1.79598    |
| cantidad          | 343   | 2.962099   | 1          |2          |3          |4          |5          |1.36637    |
| precio_unitario   | 343   | 2654.495627| 272        |1618.5     |2512.0     |3876.0     |4982       |1308.6947  |
| importe           | 343   | 7730.078717| 272        |3489.0     |6702.0     |10231.5    |24865.0    |5265.54307 |
### 6.2. Variables categoricas
|                   | count | unique | top        |freq |
|-------------------|-------|--------|------------|-----|
| nombre_mes        | 343   | 6      | May        |69   |
| dia_semana        | 343   | 7      | Tuesday    |73   |
| categoria         | 343   | 2      | Alimentos  |304  |
| medio_pago        | 343   | 4      | efectivo   |111  |
| tipo_pago         | 343   | 2      | Digital    |232  |
| ciudad            | 343   | 6      | Rio Cuarto |104  |

```python
# Variables numéricas
print("\nEstadísticas descriptivas (numéricas)")
display(df_eda.describe().T)

# Variables categóricas
print("\nEstadísticas descriptivas (categóricas)")
display(df_eda.describe(include='object').T)
```
## 7. Identificación del tipo de distribución de variables
**Distribución de variables numéricas**
|variable        |tipo de distribución |
|----------------|---------------------|
|cantidad        |unimodal             |
|precio_unitario |multimodal           |
|importe         |sesgada a la derecha |
## 8. Análisis de correlaciones entre variables principales
Columnas analizadas: 'cantidad', 'precio_unitario', 'importe'.
**Resultados:**

|                 |   cantidad |   precio_unitario |   importe |
|-----------------|------------|-------------------|-----------|
| cantidad        |      1     |            -0.07  |     0.6   |
| precio_unitario |     -0.07  |             1     |     0.68  |
| importe         |      0.6   |             0.68  |     1     |

```python
corr = df_eda[variables_corr].corr()

plt.figure(figsize=(8, 6))
sns.heatmap(corr, annot=True, cmap="Blues", fmt=".2f", vmin=-1, vmax=1)
plt.title("Matriz de correlaciones (numéricas)")
plt.tight_layout()
plt.show()
```
## 9. Detección de outliers (valores extremos)
Ponemos a prueba las variables precio unitario e importe a través del diagrama de caja y observamos valores atípicos en la variable importe (mayores a 20000)
```python
# Boxplots para detectar outliers
for col in ['precio_unitario', 'importe']:
    sns.boxplot(x=df_eda[col])
    plt.title(f"Boxplot - {col}")
    plt.show()
```
## 10. Gráficos
### 10.1. Análisis Univariado
**Histogramas de variables numéricas: cantidad, precio_unitario e importe**
```python
# Histogramas de variables numéricas
df_eda[['cantidad', 'precio_unitario', 'importe']].hist(bins=20, figsize=(10,5))
plt.suptitle('Distribución de variables numéricas')
plt.show()
```
**Histogramas de variables categóricas: categoría, medio_pago, tipo_pago, ciudad, dia_semana y nombre_mes**
````python
# Histogramas de variables categóricas
for col in ['categoria', 'medio_pago', 'tipo_pago', 'ciudad', 'dia_semana', 'nombre_mes']:
    print(df_eda[col].value_counts(normalize=True)*100)
    df_eda[col].value_counts().plot(kind='bar', figsize=(6,3), title=f'Distribución de {col}')
    plt.show()
````
### 10.2. Análisis Bivariado
**Histograma de Ventas por categoría y mes**
````python
# Histograma de Ventas por categoría y mes
ventas_categoria_mes = df_eda.groupby(['nombre_mes','categoria'])['importe'].sum().unstack()
ventas_categoria_mes.plot(kind='bar', stacked=True, figsize=(10,5))
plt.title('Ventas mensuales por categoría')
plt.ylabel('Importe total')
plt.show()
````
**Histograma de pago vs importe promedio**
````python
# Histograma de pago vs importe promedio
df_eda.groupby('medio_pago')['importe'].mean().sort_values(ascending=False).plot(kind='bar')
plt.title('Importe promedio por medio de pago')
plt.ylabel('Importe medio')
plt.show()
````
**Histograma de dia de semana vs frecuencia de compra**
````python
# Histograma de dia de semana vs frecuencia de compra
df_eda['dia_semana'].value_counts().plot(kind='bar', figsize=(6,3))
plt.title('Frecuencia de compras por día de la semana')
plt.ylabel('Cantidad de ventas')
plt.show()
````
### 10.3. Correlaciones
**Correlación cantidad, precio_unitario e importe**
````python
# Correlación cantidad, precio_unitario e importe
variables_corr =[
    "cantidad",
    "precio_unitario",
    "importe",
    ]

corr = df_eda[variables_corr].corr()

plt.figure(figsize=(8, 6))
sns.heatmap(corr, annot=True, cmap="Blues", fmt=".2f", vmin=-1, vmax=1)
plt.title("Matriz de correlaciones (numéricas)")
plt.tight_layout()
plt.show()
````
### 10.4. Gráficos de verificación y tendencia
**Gráfico de línea de tendencia temporal de ventas**
````python
# Gráfico de linea de tendencia temporal de ventas
df_eda['fecha'] = pd.to_datetime(df_eda['fecha'])
ventas_diarias = df_eda.groupby('fecha')['importe'].sum()

plt.figure(figsize=(12,5))
plt.plot(ventas_diarias, marker='o')
plt.title('Tendencia de ventas en el tiempo')
plt.ylabel('Importe total')
plt.xlabel('Fecha')
plt.show()
````
**Gráfico de línea de promedio de ventas por mes**
````python
# Gráfico de linea de promedio de ventas por mes
orden_meses = ['January', 'February', 'March', 'April', 'May', 'June',
               'July', 'August', 'September', 'October', 'November', 'December']

ventas_mensuales = (
    df_eda.groupby('nombre_mes')['importe']
    .mean()
    .reindex(orden_meses)  # reordenamos según el orden definido
)

ventas_mensuales.plot(kind='line', marker='o', figsize=(8,4))
plt.title('Promedio de gasto mensual')
plt.ylabel('Importe promedio')
plt.show()
````
**Valores atípicos de precio_unitario e importe**
````python
# Boxplots para detectar outliers
for col in ['precio_unitario', 'importe']:
    sns.boxplot(x=df_eda[col])
    plt.title(f"Boxplot - {col}")
    plt.show()
````
## 11. Interpretación de resultados
### 11.1. Observaciones del análisis univariado
+ Las ventas están distribuidas en un rango temporario de 6 meses (enero a junio). El mes de mayo es el més con más ventas.
+ Se vende todos los días de la semana. El martes es el día con mas ventas registradas.
+ Los productos más vendidos son los de categoría "Alimentos". La cantidad máxima vendida es de 5 unidades, en promedio se venden 3 unidades, con una variabilidad en los datos moderada.
+ Posee una variedad de precio por producto de amplio rango, hay productos muy baratos y muy caros, hay una variabilidad en los datos grande, en la distribución observamos rangos medios de 2000 a 3000, pero como mencionamos precios altos que generan una cola a la derecha.
+ El importe de las ventas posee mucha variabilidad, en la distribución sesgada a la derecha del histograma observamos que la cola izquierda tiende a valores extremos, en el boxplot observamos estos outliers.
+ El cliente tiene una preferencia por el tipo de pago digital (transferencia, tarjeta y qr) antes que el efectivo, aunque como medio de pago por efectivo es el mas elegido de los cuatro mencionados.
+ De las 6 ciudades de donde provienen nuestros clientes, Rio Cuarto es la ciudad que tiene más ventas registradas.
### 11.2. Observaciones del análisis bivariado
+ **Ventas por categoría y mes**: La proporción de ventas entre productos de tipo "Alimentos" y "Limpieza" por cada mes registrado, se observa que predomina los productos de tipo Alimento, y que su mayor de ventas registrada en el mes es en Mayo y que de febrero a marzo, tenemos una leve caída de ventas registradas en esos meses.
+ **Medio de pago por importe promedio**: Los importes promedio respecto al medio de pago, es que el efectivo tiene el importe promedio más alto, alrededor de 8400, lo que indica que las compras pagadas en efectivos suelen ser de mayor valor.
+ **Frecuencia de compras por día de la semana**: El martes es el día con mayor cantidad de compras, con más de 70 ventas, lo que sugiere que es el día más activo comercialmente.
### 11.3. Observaciones del análisis de correlaciones
+ El importe está fuertemente influido por el precio unitario y la cantidad, mostrando coherencia en los datos. 
+ No hay relación significativa entre el precio y la cantidad.
### 11.4. Gráficos de verificación y tendencia
+ **Tendencia temporal de ventas**: Las ventas registradas en el tiempo, podemos observar que es multimodal, hay mucha fluctuaciones, hay días que se vende bastante otras menos. No es creciente.
+ **Promedio de ventas por mes**: Las ventas registradas en el tiempo, podemos observar un máximo de importe promedio en junio, de forma creciente.
+ **Valores atípicos**: En los diagramas de cajas de:
    + **precio_unitario**: no observamos valores atípicos, una mediana 2500, si tenemos una variabilidad por productos muy caros o muy baratos.
    + **importe**: observamos valores atípicos, no quiere decir que por encima del importe 20000 tenemos compras de gran valor, pueden ser mayoristas o familiar, o de pocos productos pero muy caros.
    + **importe por categoria**: En promedio los clientes gastan un poco más en alimentos que limpieza, también hay mayor variabilidad. Hay muchos valores atípicos compras al por mayor o reposición de stock.
    + **importe por tipo de pago**: En promedio las compras en efectivo tienden a tener importe más altos que las digitales, hay mucha variabilidad. Observamos valores atípicos en digital, que podrías ser compras de alto valor o excepcionales, tendríamos que ver a que medio de pago le pertenece esos puntos críticos.
### Conlusiones
+ Se recomienda evitar incluir simultáneamente importe, precio_unitario y cantidad en modelos predictivos, ya que son variables dependientes.
+ Con respecto a los valores atípicos, nos centraremos en los observamos en el gráfico de importe.
    + Si los datos representan ventas a clientes individuales:
        + Los outliers pueden ser compras grandes o mensuales, o incluso clientes mayoristas o institucionales.
        + En ese caso, no deberías eliminarlos, sino marcarlos como segmento especial (por ejemplo, “clientes de alto gasto”).
    + Si los datos representan ventas minoristas (todas al consumidor común):
        + Algunos valores podrían ser errores de registro (por ejemplo, un importe mal cargado o una cantidad mal ingresada).
        + Ahí conviene verificarlos o suavizarlos para evitar que distorsionen el análisis.