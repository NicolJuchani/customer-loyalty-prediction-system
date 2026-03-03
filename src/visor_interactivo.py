# visor_interactivo.py

#Importamos el diccionario de texto desde documentacion.py
from documentacion import documentacion
#Declaramos un diccionario para mapear las opciones del menú a las claves del diccionario documentacion
opciones = {
            "1": "tema",
            "2": "dataset",
            "3": "estructura",
            "4": "escalas",
            "5": "pseudocódigo",
            "6": "sugerencias",
            "7": "limpieza_y_preparacion_de_la_base_de_datos",
            "8": "estadistica_descriptiva",
            "9": "identificacion_del_tipo_de_distribucion_de_variables",
            "10": "analisis_de_correlaciones_entre_variables_principales",
            "11": "deteccion_de_outliers",
            "12": "graficos",
            "13": "interpretacion_de_resultados",
            "14": "objetivo",
            "15": "algoritmo_elegido",
            "16": "entradas_X_y_salida_Y",
            "17": "metricas_de_evaluacion",
            "18": "modelo_ML_implementado",
            "19": "division_train/test_y_entrenamiento",
            "20": "prediccion_y_metricas_calculadas",
            "21": "resultados"

        }
#Función para mostrar el menú de opciones al usuario
def mostrar_menu():
    """
    Imprime en pantalla las opciones del menú de documentación.
    El usuario elige un número para ver la sección correspondiente.
    """

    print("\nMenú de opciones:")
    print("1.  Tema, problema y solución")
    print("2.  Dataset de referencia")
    print("3.  Estructura por tabla")
    print("4.  Escalas de medición")
    print("5.  Pseudocódigo")
    print("6.  Sugerencias y mejoras con Copilot")
    print("7.  Limpieza y preparación de la base de datos")
    print("8.  Estadística descriptivas")
    print("9.  Identificación del tipo de distribución de variables")
    print("10. Análisis de correlaciones entre variables principales")
    print("11. Detección de outliers")
    print("12. Gráficos")
    print("13. Interpretación de resultados")
    print("14. Objetivo")
    print("15. Algoritmo elegido y justificación")
    print("16. Entradas X y Salida Y")
    print("17. Métricas de evaluación")
    print("18. Modelo ML implementado")
    print("19. División train/test y entrenamiento")
    print("20. Predicción y métricas calculadas")
    print("21. Resultados en uno o más gráficos")
    print("22. Salir")

#Función principal que ejecuta el programa
def main():
    """
    Ciclo principal del menu.
    Permite al usuario elegir una opción y muestra el texto correspondiente.
    El ciclo se repite hasta que el usuario elija salir.
    """    
    while True:
        mostrar_menu()                                              #Mostramos el menú
        opcion = input("Seleccione una opción: ")                   #Leemos la opción del usuario
        if opcion in opciones:                                      #Si la opción está en el diccionario opciones
            print(documentacion[opciones[opcion]])                  #Mostramos el texto correspondiente a esa opción
                                                                    #Consultamos al usuario si quiere regresar al menú o salir
            regresar_al_menu = input("¿Volver al menú? \nPresione S (Si) para regresar al menu, \nCualquier tecla para salir:\n").lower()  
            if regresar_al_menu != "s": 
                print("Saliendo del programa. ¡Hasta luego!") 
                break
        elif opcion == "22": 
            print("Saliendo del programa. ¡Hasta luego!") 
            break
        else:                                                       #Si la opción no es válida, no esta en el diccionario y no es 6
            print("Opción no válida. Por favor, intente de nuevo.")
        
#Punto de entrada del programa
#Esto permite que el archivo se ejecute directamente
if __name__ == "__main__":
    main()