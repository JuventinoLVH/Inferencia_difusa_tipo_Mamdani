from libreria.funciones_de_membresia import *

##
ERROR = (0,2000)
VOL   = (0,20)

## Fusificador
var_fusificador = [
    ("input_error",ERROR, [
        ("eNP",lambda x : triangular(x,0,0,1000) ),
        ("eC", lambda x : triangular(x,0,1000,2000) ),
        ("ePP",lambda x : triangular(x,1000,2000,20000) ),
    ]),
]

## Defuzzificador
var_defusificador = ("voltaje", VOL, [
    ("vNP",lambda x : triangular(x,0,0,10) ),
    ("vC", lambda x : triangular(x,0,10,20) ),
    ("vPP",lambda x : triangular(x,10,20,20) )
])

## Reglas de inferencia
reglas_de_inferencia = {
    "eNP": "vPP",
    "eC":  "vC",
    "ePP": "vNP",
}
