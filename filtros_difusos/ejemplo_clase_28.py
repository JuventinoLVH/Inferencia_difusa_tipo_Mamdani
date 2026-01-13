from libreria.funciones_de_membresia import *

##
ERROR = (-20,20)
VOL   = (-12,12)

## Fusificador
var_fusificador = [
    ("input_error",ERROR, [
        ("eNG",lambda x : trapezoidal(x,-20,-20,-10,-5) ),
        ("eNP",lambda x : triangular(x,-10,-5,0) ),
        ("eC", lambda x : triangular(x,-5,0,5) ),
        ("ePP",lambda x : triangular(x,0,5,10) ),
        ("ePG",lambda x : trapezoidal(x,5,10,20,20) )
    ]),
]

## Defuzzificador
var_defusificador = ("voltaje", VOL, [
    ("vNG",lambda x : trapezoidal(x,-12,-12,-6,-3) ),
    ("vNP",lambda x : triangular(x,-6,-3,0) ),
    ("vC", lambda x : triangular(x,-3,0,3) ),
    ("vPP",lambda x : triangular(x,0,3,6) ),
    ("vPG",lambda x : trapezoidal(x,3,6,12,12) )
])

## Reglas de inferencia
reglas_de_inferencia = {
    "eNG": "vPG",
    "eNP": "vPP",
    "eC":  "vC",
    "ePP": "vNP",
    "ePG": "vNG"
}
