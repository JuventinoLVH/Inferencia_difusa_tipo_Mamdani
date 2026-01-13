from libreria.funciones_de_membresia import *

##
ERROR = (0,2000)
VOL   = (0,12)

## Fusificador
var_fusificador = [
    ("input_error",ERROR, [
        ("eNP",lambda x : triangular(x,0, 0, 1000) ),
        ("eC", lambda x : triangular(x,0, 1000, 2000) ),
        ("ePP",lambda x : triangular(x,1000, 2000, 2000) )
    ]),
]

## Defuzzificador
var_defusificador = ("voltaje", VOL, [
    ("vNP",lambda x : triangular(x,0, 0, 6) ),
    ("vC", lambda x : triangular(x,0, 6, 12) ),
    ("vPP",lambda x : triangular(x,6, 12, 12) )
])

## Reglas de inferencia
reglas_de_inferencia = {
    "eNP": "vPP",
    "eC":  "vC",
    "ePP": "vNP"
}
