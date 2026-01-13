from matplotlib import pyplot as plt
import numpy as np

## Definición de funciones de membresía

def triangular(x, a, b, c):
    if a < x <= b:
        return (x - a) / (b - a)
    if b <= x < c:
        return (c - x) / (c - b)
    return 0
    
def trapezoidal(x, a, b, c, d):
    if a < x <= b:
        return (x - a) / (b - a)
    if b < x <= c:
        return 1
    if c < x < d:
        return (d - x) / (d - c)
    return 0

def gaussiana(x, mean, sigma):
    return np.exp(-0.5 * ((x - mean) / sigma) ** 2)

def sigmoidal(x, a, c):
    return 1 / (1 + np.exp(-a * (x - c)))

def tipo_z(x, a, b):
    return 1 - ( 1/(1 + np.exp(-a * (x - b))))

def campana_generalizada(x, a, b, x0):
    return 1 / (1 + abs((x - x0) / a) ** (2 * b))


