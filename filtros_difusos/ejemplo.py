from libreria.funciones_de_membresia import *

##
ERROR_e = (0,2000)
ERROR_o = (0,2000)
VOL = (0,12)

## Fusificador
var_fusificador = [
    ("input_error",ERROR_e, [
        ("eNM",lambda x: trapezoidal(x,0, 0, 300, 600) ),
        ("eNP",lambda x: triangular(x,400, 800, 1200) ),
        ("eC", lambda x: triangular(x,500, 1000, 1500) ),
        ("ePP",lambda x: triangular(x,800, 1200, 1600) ),
        ("ePM",lambda x: trapezoidal(x,1400,1700, 2000, 2000) )
    ]),
    ("otra_variable",ERROR_o, [
        ("oNP",lambda x: triangular(x,0, 0, 1000) ),
        ("oC", lambda x: triangular(x,0, 1000, 2000) ),
        ("oPP",lambda x: triangular(x,1000, 2000, 2000) )
    ])
]

## Defuzzificador

var_defusificador = ("voltaje", VOL, [
    ("vNP",lambda x :triangular(x,0, 0, 6) ),
    ("vC", lambda x :triangular(x,0, 6, 12) ),
    ("vPP",lambda x :triangular(x,6, 12, 12) )
])

## Reglas de inferencia
_orden_de_inferencia = ["input_error", "otra_variable"]

reglas_de_inferencia = { 
    "eNM": {
        "oNP": "vNP", 
        "oC" : "vNP", 
        "oPP": "vNP"
    },
    "eNP": {
        "oNP": "vNP", 
        "oC":  "vNP", 
        "oPP": "vC"
    },
    "eC" : {
        "oNP": "vNP", 
        "oC" : "vC", 
        "oPP": "vPP"
    },
    "ePP": {
        "oNP": "vC", 
        "oC" : "vPP", 
        "oPP": "vPP"
    },
    "ePM": {
        "oNP": "vPP", 
        "oC" : "vPP", 
        "oPP": "vPP"
    },
}

