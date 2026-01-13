## Inferencias de tipo mandani
from matplotlib import pyplot as plt
import array
import numpy as np

#---------------------------------------------
##                 Fusificador                 
#---------------------------------------------
def Fusificador(entradas, fusificadores):
    """ Convierte las entradas reales en valores fuzzy

        entradas: Diccionario con las entradas reales
            {"A": 60, "B": 35 }
        fusificadores: Lista de tuplas con: variable de entrada, funciones de pertenencia con su etiqueta
            [ ("A",_DIMENCION , [ ("A_1", lambda x: 1 / (1 + e**( 0.3*( x - 50) ))) ), ... ], ... ],
        retorna: Diccionario con las etiquetas y su valor de pertenencia según las entradas
            { "A_1": 0.73, "A_2": 0.27, "B_1": 0.61, "B_2": 0.39 }

        Pasa del mundo real al mundo fuzzy
    """
    grados_pertenencias = {}

    for variables in fusificadores:
        nombre_regla        = variables[0]
        reglas_pertenencia  = variables[2]
        val_entrada         = entradas[nombre_regla]

        for regla in reglas_pertenencia:
            etiqueta            = regla[0]
            funcion_pertenencia = regla[1]
            grados_pertenencias[etiqueta] = funcion_pertenencia(val_entrada)

            
    return grados_pertenencias


#---------------------------------------------
##           Mecanismo de inferencia           
#---------------------------------------------

def Inferencia_mandani(entradas_fuzzy, reglas_de_inferencia):
    """ Relaciona las entradas fuzzy con los conjuntos fuzzy de salida según las reglas de inferencia

        entradas_fuzzy: Diccionario con las etiquetas y su valor de pertenencia 
            { "A_1": 0.73, "A_2": 0.27, "B_1": 0.61, "B_2": 0.39 }
        reglas_de_inferencia: Diccionario anidado con las reglas de inferencia
            { "A_1": { "B_1" : "C_1", ... }, B_2": { ... }, ... }
        retorna: Lista de tuplas con las etiquetas de salida y su grado de pertenencia
            { "C_1": 0.61, ..., "C_N": 0.27 }

        Las reglas de inferencia se leen como : Si 'A_1' y 'B_1' entonces 'C_1'
    """
    def agregacion( val_minimo, regla):
        if(type(regla) is str): # S_norma: maximo
            if(regla in grados_salida): grados_salida[regla] = max( grados_salida[regla], val_minimo )
            else: grados_salida[regla] = val_minimo
            return

        for var in regla.keys(): # T_norma: minimo
            agregacion( min( entradas_fuzzy[var], val_minimo )  , regla[var] )

    grados_salida = {}
    agregacion( 1 , reglas_de_inferencia )

    return grados_salida


#---------------------------------------------
##             Defuzzificadores                
#---------------------------------------------

def Mandani_centroide( grados_salida, conjunto_salidas, paso = 0.01): 
    """ Desfuzifica la salida usando el método del centroide (por áreas compuestas) en los conjuntos de salida

        grados_salida: Diccionario con las etiquetas de salida y su grado de pertenencia a los conjuntos de salida
            { "C_1": 0.61, ..., "C_N": 0.27 }
        conjunto_salidas: Lista de tuplas con: variable de entrada, funciones de pertenencia con su etiqueta
            [ ("C",_DIMENCION , [ ("C_1", lambda x: 1 / (1 + e**( 0.3*( x - 50) ))) ), ... ], ... ],
        retorna: Un solo valor representando la salida real
            8

        Cada una de los conjuntos de salida se recorta( min(pertenencia, val_grafica) ) según su grado de 
        pertenencia y se calcula el centroide del área compuesta resultante.(max(área compuesta)) 
    """ 
    r_min, r_max = conjunto_salidas[1]
    area_total = 0
    area_momento = 0

    for i in np.arange(r_min, r_max + paso, paso):
        area_compuesta = 0
        for conjunto in conjunto_salidas[2]:
            etiqueta        = conjunto[0]
            funcion_pertenencia = conjunto[1]

            membrecia = min( funcion_pertenencia(i), grados_salida[etiqueta] )
            area_compuesta = max(area_compuesta, membrecia)

        area_momento += area_compuesta * i 
        area_total   += area_compuesta 

    return area_momento / area_total if area_total != 0 else 0


def Mandani_Media( grados_salida, conjunto_salidas, paso = 0.01): 
    """ Desfuzifica la salida usando el método la media de la máxima pertenencia

        grados_salida: Diccionario con las etiquetas de salida y su grado de pertenencia a los conjuntos de salida
            { "C_1": 0.61, ..., "C_N": 0.27 }
        conjunto_salidas: Lista de tuplas con: variable de entrada, funciones de pertenencia con su etiqueta
            [ ("C",_DIMENCION , [ ("C_1", lambda x: 1 / (1 + e**( 0.3*( x - 50) ))) ), ... ], ... ],
        retorna: Un solo valor representando la salida real
            8

        Promedia los valores de salida que tiene el máximo grado de pertenencia
    """ 
    membrecia_max   = max( grados_salida, key=grados_salida.get )
    conjunto_max    = list(filter( lambda x: x[0] == membrecia_max, conjunto_salidas[2] ))[0]
    fun_pertenencia = conjunto_max[1]
    promedio        = 0

    r_min, r_max    = conjunto_salidas[1]
    dimencion = np.arange(r_min, r_max + paso, paso)

    valores_max = list(filter( lambda x: fun_pertenencia(x) == grados_salida[membrecia_max], dimencion ))
    return np.mean( valores_max )


def Mandani_Bicectris( grados_salida, conjunto_salidas, paso = 0.01): 
    """ Desfuzifica la salida usando el método la media de la bisectriz

        grados_salida: Diccionario con las etiquetas de salida y su grado de pertenencia a los conjuntos de salida
            { "C_1": 0.61, ..., "C_N": 0.27 }
        conjunto_salidas: Lista de tuplas con: variable de entrada, funciones de pertenencia con su etiqueta
            [ ("C",_DIMENCION , [ ("C_1", lambda x: 1 / (1 + e**( 0.3*( x - 50) ))) ), ... ], ... ],
        retorna: Un solo valor representando la salida real
            8

        Retorna el valor que divide el área total en dos partes iguales
    """ 
    r_min, r_max = conjunto_salidas[1]
    sumatoria_area = []
    area_momento = 0
    area_total = 0

    dimencion = np.arange(r_min, r_max + paso, paso)
    for i in dimencion:
        area_compuesta = 0

        for conjunto in conjunto_salidas[2]:
            etiqueta        = conjunto[0]
            funcion_pertenencia = conjunto[1]

            membrecia = min( funcion_pertenencia(i), grados_salida[etiqueta] )
            area_compuesta = max(area_compuesta, membrecia)

        area_total   += area_compuesta 
        # Mapeamos el area con su indice
        sumatoria_area.append( area_total )

    objetivo = area_total / 2
    min_i, max_i = 0, len(dimencion) - 1
    centro = min_i + ((max_i - min_i) // 2 )

    while( min_i < max_i ):
        if( sumatoria_area[centro] == objetivo ):
            break
        if( sumatoria_area[centro] > objetivo ):
            max_i = centro - 1
        else:
            min_i = centro + 1

        centro = min_i + ((max_i - min_i) // 2 )
    return dimencion[centro]


#---------------------------------------------
##                  Gráficas                   
#---------------------------------------------

def Plot_reglas(var_fusificador, var_defusificador, entradas_reales, membrecias, reglas_pretenencia, paso = 0.01):
    total = len(var_fusificador) + 2    

    # Primer bloque: variables de entrada
    for index, variable in enumerate(var_fusificador, start=1):
        nombre_regla        = variable[0]
        dim_min, dim_max    = variable[1]
        reglas_pertenencia  = variable[2]
        val_entrada         = entradas_reales[nombre_regla]

        plt.subplot(total, 1, index)
        for regla in reglas_pertenencia:
            etiqueta            = regla[0]
            funcion_pertenencia = regla[1]

            x = np.linspace(dim_min, dim_max, 1000)
            y = [funcion_pertenencia(n) for n in x]

            plt.axvline(x=val_entrada,  linestyle='--', label='Entrada real')
            plt.plot(x, y, label=etiqueta)
            plt.title(f'{nombre_regla} = {val_entrada}')

    # Segundo bloque: Pertenencia de las reglas


    # tercer bloque: variable de salida
    plt.subplot(total, 1, total - 1)
    nombre_regla        = var_defusificador[0]
    dim_min, dim_max    = var_defusificador[1]
    reglas_pertenencia  = var_defusificador[2]
    x = np.linspace(dim_min, dim_max, 1000)

    pol_compuesto = [-1] * len(x)
    for regla in reglas_pertenencia:
        etiqueta            = regla[0]
        funcion_pertenencia = regla[1]
        grado_membresia = membrecias.get(etiqueta, 0)

        y = [funcion_pertenencia(n) for n in x]
        y_recortada = [min(grado_membresia, val) for val in y]
        pol_compuesto = [ max( pol_compuesto[i], y_recortada[i] ) for i in range(len(y)) ]
 
        plt.plot(x, y, label=etiqueta)
        color = plt.gca().lines[-1].get_color()

        plt.fill_between(x, 0, y_recortada, color='gray', alpha=0.5)
        plt.axhline(y=grado_membresia, linestyle='--', color=color)

        plt.title(f'Salida fuzzy')
        plt.legend()


    # Ultimo plot: Areas fuzzy recortada junto al valor del centroide
    plt.subplot(total, 1, total )
    r_mandani = Mandani_centroide( membrecias, var_defusificador, paso )
    r_media   = Mandani_Media( membrecias, var_defusificador, paso )
    r_bisectriz = Mandani_Bicectris( membrecias, var_defusificador, paso )

    plt.plot(x, pol_compuesto, label='Área compuesta')
    plt.axvline(x=r_mandani, color='green', linestyle='--', label='Centroide')
    plt.axvline(x=r_media, color='orange', linestyle='--', label='Media de la máxima')
    plt.axvline(x=r_bisectriz, color='purple', linestyle='--', label='Bisectriz')
    plt.legend()

    plt.show()
   


