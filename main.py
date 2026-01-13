#---------------------------------------------
##                  Imports                   
#---------------------------------------------

from matplotlib import pyplot as plt
import array
import numpy as np

from libreria.inferencia_difusa_Mamdani import Fusificador,Inferencia_mandani,Mandani_centroide,Plot_reglas


from filtros_difusos.ejemplo_boletin import conjunto_entrada as boletin_entradas, \
conjunto_salidas as boletin_salidas, reglas_de_inferencia as boletin_reglas

from filtros_difusos.clase_10_10 import var_fusificador as clase_10_entradas, \
var_defusificador as clase_10_salida, reglas_de_inferencia as clase_10_reglas

from filtros_difusos.clase_30 import var_fusificador as clase_30_entradas, \
var_defusificador as clase_30_salida, reglas_de_inferencia as clase_30_reglas

from filtros_difusos.ejemplo_clase_28 import var_fusificador as clase_28_entradas, \
var_defusificador as clase_28_salida, reglas_de_inferencia as clase_28_reglas

from filtros_difusos.ejemplo import var_fusificador as ejemplo_entradas, \
var_defusificador as ejemplo_salidas, reglas_de_inferencia as ejemplo_reglas
    
#---------------------------------------------
##                    Utils                    
#---------------------------------------------
def Ejecutar_inferencia(entradas, salidas, reglas, valores_entrada):
    entradas_fuzzy = Fusificador(valores_entrada, entradas)
    control_fuzzy = Inferencia_mandani(entradas_fuzzy, reglas)
    salida_del_sistema = Mandani_centroide( control_fuzzy, salidas,0.001)
    Plot_reglas(entradas, salidas, valores_entrada, control_fuzzy, reglas)

    print("Entradas reales:", valores_entrada)
    print("Salida del sistema difuso:", salida_del_sistema)

    return salida_del_sistema

def Print_menu(options:list) :
    print("-----------------------------------")
    print("Seleccione una opción:")
    choice = -1

    while( choice < 0 or choice >= len(options) ):
        for i, option in enumerate(options):
            print(f"{i}. {option}")
        choice = int(input("Ingrese el número de la opción deseada: "))
        if 0 <= choice < len(options):
            return choice
        else:
            print("Opción inválida. Intente de nuevo.")

#---------------------------------------------
##                    Main                     
#---------------------------------------------
opciones_menu = [
    "Salir",
    "Ejemplo del boletín",
    "Clase 10 Octubre ",
    "Clase 30 Octubre",
    "Clase 28 Noviembre",
    "Ejemplo básico",
]

def main():
    print("Sistema de Inferencia Difusa")
    opcion = -1
    while opcion != 0:
        opcion = Print_menu(opciones_menu)
        if opcion == 1:
            print
            entradas = {"A": 60, "B": 35}
            Ejecutar_inferencia(boletin_entradas, boletin_salidas, boletin_reglas, entradas)

        elif opcion == 2:
            entradas = {"input_error": 600 }
            Ejecutar_inferencia(clase_10_entradas, clase_10_salida, clase_10_reglas, entradas)

        elif opcion == 3:
            entradas = {"input_error": 1290 }
            Ejecutar_inferencia(clase_30_entradas, clase_30_salida, clase_30_reglas, entradas)

        elif opcion == 4:
            entradas = {"input_error": -6.5 }
            Ejecutar_inferencia(clase_28_entradas, clase_28_salida, clase_28_reglas, entradas)
            
        elif opcion == 5:
            entradas = {"input_error": 1200 , "otra_variable": 700 }
            Ejecutar_inferencia(ejemplo_entradas, ejemplo_salidas, ejemplo_reglas, entradas)

        elif opcion == 0:
            print("Adiós!")
            break

        print("Desea realizar otra operación?(Y/N)")
        continuar = input().strip().lower()
        if continuar == 'n': break

    

if __name__ == "__main__":
    main()
