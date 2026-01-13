# https://www.boletin.upiita.ipn.mx/index.php/ciencia/845-cyt-numero-75/1760-como-disenar-un-sistema-de-inferencia-difusa-de-tipo-mamdani
from libreria.funciones_de_membresia import *
from numpy import e


## Fusificador
_DIMENCION = (0,100)
conjunto_entrada = [
    ("A",_DIMENCION , [
        ("A_1", lambda x: 1 / (1 + e**( 0.3*( x - 50) )) ),
        ("A_2", lambda x: 1 / (1 + e**( -0.3*( x - 50) )) ),
    ]),
    ("B",_DIMENCION ,[
        ("B_1", lambda x: e**( -0.5 * ((x-25)/20)** 2 ) ),
        ("B_2", lambda x: e**( -0.5 * ((x-75)/20)** 2 ) ),
    ])
]

## Defuzzificador
conjunto_salidas = ("C", _DIMENCION, [
    ("C_1", lambda x: 1 / (1 + e**( 0.3*( x - 50) )) ) ,
    ("C_2", lambda x: e**( -0.5 * ((x-75)/20)** 2 ) ),
])

## Reglas de inferencia
reglas_de_inferencia = { 
    "A_1": {
        "B_1" : "C_1", 
        "B_2" : "C_1", 
    },
    "A_2": {
        "B_1" : "C_2", 
        "B_2" : "C_2", 
    },
}
