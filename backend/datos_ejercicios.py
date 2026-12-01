"""Datos precargados de los 131 ejercicios de la Guía de Examen Final (Unidades I, II y IV)."""

from __future__ import annotations

DATOS_EJERCICIOS: dict[int, dict] = {
    # ═══════════════════════════════════════════════════════════════════════
    # UNIDAD I: Ecuaciones Lineales (1 al 60)
    # ═══════════════════════════════════════════════════════════════════════
    # Sistemas 3x3 y 2x2 (1-11)
    1:  {"modulo": "sistemas", "metodo": "Gauss-Jordan", "A": [[1, 2, 1], [2, -1, 3], [3, 1, -1]], "b": [-6, 19, 1]},
    2:  {"modulo": "sistemas", "metodo": "Gauss-Jordan", "A": [[4, -2, -1], [1, 2, -3], [2, -3, -4]], "b": [-4, 16, 3]},
    3:  {"modulo": "sistemas", "metodo": "Gauss-Jordan", "A": [[2, 3, 1], [5, 3, 4], [1, 1, -1]], "b": [1, 2, 1]},
    4:  {"modulo": "sistemas", "metodo": "Gauss-Jordan", "A": [[3, 1, -1], [1, -1, 2], [2, 1, 1]], "b": [1, 3, 2]},
    5:  {"modulo": "sistemas", "metodo": "Gauss-Jordan", "A": [[2, 1, 1], [1, -1, 2], [3, 1, -1]], "b": [2, 4, 1]},
    6:  {"modulo": "sistemas", "metodo": "Gauss-Jordan", "A": [[2, -1, 1], [1, 1, 1], [1, 2, -1]], "b": [3, 6, 2]},
    7:  {"modulo": "sistemas", "metodo": "Gauss-Jordan", "A": [[1, 2, -1], [2, 4, -2], [1, -1, 1]], "b": [3, 5, 2]},
    8:  {"modulo": "sistemas", "metodo": "Gauss-Jordan", "A": [[1, 5], [-2, -7]], "b": [7, -5]},
    9:  {"modulo": "sistemas", "metodo": "Gauss-Jordan", "A": [[3, 6], [5, 7]], "b": [-3, 10]},
    10: {"modulo": "sistemas", "metodo": "Gauss-Jordan", "A": [[1, 2], [3, -2]], "b": [-13, 1]},
    11: {"modulo": "sistemas", "metodo": "Gauss-Jordan", "A": [[1, 2], [1, -1]], "b": [4, 1]},

    # REF vs RREF (12-13: análisis visual; se carga el inciso a como referencia)
    12: {"modulo": "sistemas", "metodo": "Gauss-Jordan", "A": [[1, 0, 0], [0, 1, 0], [0, 0, 1]], "b": [0, 0, 1], "nota": "Visual (incisos a–e): revisa pivotes=1 y ceros arriba/abajo."},
    13: {"modulo": "sistemas", "metodo": "Gauss-Jordan", "A": [[1, 0, 1], [0, 1, 1], [0, 0, 0]], "b": [0, 0, 0], "nota": "Visual (incisos a–c): revisa pivotes=1 y filas nulas al final."},

    # RREF, pivotes, variables libres y solución paramétrica (14-27)
    14: {"modulo": "sistemas", "metodo": "Gauss-Jordan", "A": [[1, 2, 4, 8], [2, 4, 6, 8], [3, 6, 9, 12]], "b": [0, 0, 0]},
    15: {"modulo": "sistemas", "metodo": "Gauss-Jordan", "A": [[1, 2, 4, 5], [2, 4, 5, 4], [4, 5, 4, 2]], "b": [0, 0, 0]},
    16: {"modulo": "sistemas", "metodo": "Gauss-Jordan", "A": [[1, -3, -5], [0, 1, 1]], "b": [0, 3]},
    17: {"modulo": "sistemas", "metodo": "Gauss-Jordan", "A": [[1, 2, 3, 4, 5], [0, 1, 1, 1, 1], [0, 0, 1, 2, 3], [0, 0, 0, 1, 1]], "b": [10, 3, 4, 2]},
    18: {"modulo": "sistemas", "metodo": "Gauss-Jordan", "A": [[1, 1, 1, 1, 1], [1, 1, 1, 1, 1], [0, 0, 1, 2, 1], [0, 0, 0, 1, 1]], "b": [5, 5, 3, 2]},
    19: {"modulo": "sistemas", "metodo": "Gauss-Jordan", "A": [[1, 1, 1, 1, 1], [0, 1, 2, 1, 0], [0, 0, 1, 2, 1], [0, 0, 0, 1, 1]], "b": [5, 4, 3, 2]},
    20: {"modulo": "sistemas", "metodo": "Gauss-Jordan", "A": [[1, 1, 1, 1], [2, 2, 2, 2], [1, -1, 1, -1], [3, 1, 2, 1]], "b": [6, 12, 0, 10]},
    21: {"modulo": "sistemas", "metodo": "Gauss-Jordan", "A": [[1, 2, 1, 0, 1], [2, 4, 0, 1, 2], [1, 2, 1, 1, 1], [3, 6, 2, 1, 4]], "b": [3, 6, 4, 9]},
    22: {"modulo": "sistemas", "metodo": "Gauss-Jordan", "A": [[1, 0, 2, 1, 3], [0, 1, 1, 2, 1], [2, 0, 4, 2, 6], [1, 1, 3, 3, 4]], "b": [4, 3, 8, 7]},
    23: {"modulo": "sistemas", "metodo": "Gauss-Jordan", "A": [[1, 2, 3, 0, 1], [2, 4, 6, 0, 2], [1, 2, 3, 0, 1]], "b": [4, 8, 5]},
    24: {"modulo": "sistemas", "metodo": "Gauss-Jordan", "A": [[1, 2, 0, 1, 1], [0, 1, 1, 0, 0], [0, 0, 1, 1, -1], [0, 0, 0, 1, 2], [0, 0, 0, 0, 1]], "b": [4, 2, 3, 5, 1]},
    25: {"modulo": "sistemas", "metodo": "Gauss-Jordan", "A": [[1, 2, 1, 0, 3], [2, 4, 2, 0, 6], [1, 0, -1, 1, 0], [0, 1, 1, 1, 0], [2, 2, 1, 1, 3]], "b": [6, 12, 0, 3, 5]},
    26: {"modulo": "sistemas", "metodo": "Gauss-Jordan", "A": [[1, 2, 1, -1], [2, 4, 3, 1], [1, 2, 2, 2]], "b": [5, 14, 9]},
    27: {"modulo": "sistemas", "metodo": "Gauss-Jordan", "A": [[1, -2, -1, 3], [-2, 4, 5, -5], [3, -6, -6, 8]], "b": [0, 3, 2]},

    # Forma matricial Ax = b (28-30)
    28: {"modulo": "sistemas", "metodo": "Gauss-Jordan", "A": [[3, 2, -1], [-1, 0, 4], [0, 2, 3]], "b": [5, 2, -1]},
    29: {"modulo": "sistemas", "metodo": "Gauss-Jordan", "A": [[1, -1, 0], [2, 1, 1], [0, 1, -1]], "b": [1, 2, 0]},
    30: {"modulo": "sistemas", "metodo": "Gauss-Jordan", "A": [[1, 1, 0], [2, -1, 1], [0, 1, 2]], "b": [3, 4, 3]},

    # Producto Av (31-33)
    31: {"modulo": "matrices", "A": [[1, 2, 0], [-1, 3, 2], [2, 0, -1]], "B": [[2], [-1], [3]]},
    32: {"modulo": "matrices", "A": [["1/2", 0, "1/3"], [0, "1/2", "1/3"], ["1/3", "1/3", 0]], "B": [[1], [1], [1]]},
    33: {"modulo": "matrices", "A": [[2, 1, -1], [1, 1, 0], [0, 1, 1]], "B": [[1], [2], [1]]},

    # Operaciones con vectores (34)
    34: {"modulo": "operaciones_vectores", "vectores": [[-1, 2], [-3, -1]], "escalar": "-2", "nota": "Inciso a) cargado. Para b): u=[3,2], v=[2,-1]."},

    # Ecuación vectorial <-> sistema (35-38)
    35: {"modulo": "sistemas", "metodo": "Gauss-Jordan", "A": [[3, 5], [-2, 0], [8, -9]], "b": [2, -3, 8]},
    36: {"modulo": "sistemas", "metodo": "Gauss-Jordan", "A": [[3, 7, -2], [-2, 3, 1]], "b": [0, 0]},
    37: {"modulo": "sistemas", "metodo": "Gauss-Jordan", "A": [[0, 1, 5], [4, 6, -1], [-1, 3, -8]], "b": [0, 0, 0]},
    38: {"modulo": "sistemas", "metodo": "Gauss-Jordan", "A": [[3, -2, 4], [-2, -7, 5], [5, 4, -3]], "b": [3, 1, 2]},

    # Combinación lineal (39-42)
    39: {"modulo": "operaciones_vectores", "vectores": [[1, 0, -2], [-4, 3, 8], [2, 5, -4]], "b": [3, -7, -3]},
    40: {"modulo": "operaciones_vectores", "vectores": [[1, -2, 0], [0, 1, 2], [5, -6, 8]], "b": [2, -1, 6]},
    41: {"modulo": "operaciones_vectores", "vectores": [[1, -2, 0], [0, 1, 2], [5, -6, 8]], "b": [2, -1, 6]},
    42: {"modulo": "operaciones_vectores", "vectores": [[1, 0, 1], [-2, 3, -2], [-6, 7, 5]], "b": [11, -5, 9]},

    # Parámetro h (43)
    43: {"modulo": "sistemas", "metodo": "Gauss-Jordan", "A": [[1, 5, -3], [-1, -4, 1], [-2, -7, 0]], "b": [-4, 3, 5], "nota": "Con parámetro h: se precargó h=5 para comprobar consistencia."},

    # Independencia lineal (44-48)
    44: {"modulo": "vectores", "vectores": [[3, 2, -4], [-6, 1, 7]], "nota": "Inciso a) {u,v}. Cambia por w o z según el inciso pedido."},
    45: {"modulo": "vectores", "vectores": [[3, 2, -4], [-6, 1, 7], [0, -5, 2]], "nota": "Verifica los vectores w y z del enunciado común 44–45."},
    46: {"modulo": "vectores", "vectores": [[1, 0], [-4, 1], [-7, 8]], "nota": "Base {x, x²}: 3 vectores en R² => siempre L.D."},
    47: {"modulo": "vectores", "vectores": [[1, 0, 3], [2, 0, 1]]},
    48: {"modulo": "vectores", "vectores": [[1, 1, 2], [1, 0, 1], [1, 1, 1]]},

    # Intersección de planos (49)
    49: {"modulo": "sistemas", "metodo": "Gauss-Jordan", "A": [[1, 4, -5], [2, -1, 8]], "b": [0, 9]},

    # Problemas de aplicación (50-60)
    50: {"modulo": "sistemas", "metodo": "Gauss-Jordan", "A": [[30, 40], [600, 380]], "b": [240, 2824]},
    51: {"modulo": "sistemas", "metodo": "Gauss-Jordan", "A": [[2, 0, -1, 0], [3, 0, 0, -2], [0, 1, 0, -1]], "b": [0, 0, 0]},
    52: {"modulo": "sistemas", "metodo": "Gauss-Jordan", "A": [[1, 0, -3, 0, 0], [1, 8, -5, -2, 0], [1, 6, -6, 0, -1], [3, 7, -7, -1, -2]], "b": [0, 0, 0, 0]},
    53: {"modulo": "sistemas", "metodo": "Gauss-Jordan", "A": [[3, 0, -2, 0, 0], [1, 3, -1, 0, -2], [0, 1, 0, -1, 0], [0, 1, 0, 0, -1], [1, 0, 0, -2, 0]], "b": [0, 0, 0, 0, 0]},
    54: {"modulo": "sistemas", "metodo": "Gauss-Jordan", "A": [[2, 0, -1, 0], [3, 0, 0, -1], [0, 2, -3, -2], [0, 1, -3, 0]], "b": [0, 0, 0, 0]},
    55: {"modulo": "sistemas", "metodo": "Gauss-Jordan", "A": [[1, 0, -6, 0], [0, 2, -12, 0], [2, 1, -6, -2]], "b": [0, 0, 0]},
    56: {"modulo": "sistemas", "metodo": "Gauss-Jordan", "A": [[1, 1, 0, 0, 0, 0], [0, 1, 1, 0, 0, 0], [0, 0, 1, 1, 0, 0], [0, 0, 0, 1, 1, 0], [1, 0, 0, 0, 1, 1]], "b": [120, 110, 80, 130, 100], "nota": "Red de flujo: confirma los sentidos de flechas de la figura p. 13."},
    57: {"modulo": "sistemas", "metodo": "Gauss-Jordan", "A": [[130, 110], [3, 4], [20, 18], [5, 2]], "b": [295, 9, 48, 8]},
    58: {"modulo": "sistemas", "metodo": "Gauss-Jordan", "A": [["0.9", "-0.1", "-0.2"], ["-0.8", "0.9", "-0.4"], ["-0.1", "-0.8", "0.6"]], "b": [0, 0, 0]},
    59: {"modulo": "sistemas", "metodo": "Gauss-Jordan", "A": [[2, 3, 5], [10, 8, 16], [3, 4, 6]], "b": [180, 600, 240]},
    60: {"modulo": "sistemas", "metodo": "Gauss-Jordan", "A": [[1, 1, 1], ["0.04", "0.06", "0.08"], [-2, 0, 1]], "b": [12000, 780, 0]},

    # ═══════════════════════════════════════════════════════════════════════
    # UNIDAD II: Álgebra de Matrices y Determinantes (61 al 100)
    # ═══════════════════════════════════════════════════════════════════════
    # Distributiva A(u+v) = Au + Av (61-63)
    61: {"modulo": "propiedades", "pestana": "Linealidad", "A": [[3, -2], [4, 1]], "u": [2, -1], "v": [1, 3]},
    62: {"modulo": "propiedades", "pestana": "Linealidad", "A": [["1/2", "1/3"], ["-1/3", "1/2"]], "u": [1, 0], "v": [0, 1]},
    63: {"modulo": "propiedades", "pestana": "Linealidad", "A": [[2, -1], [1, 3]], "u": [1, 2], "v": [3, -1]},

    # Operaciones combinadas y transpuesta (64-68)
    64: {"modulo": "matrices", "A": [[3, -1], [0, -3], [5, 1]], "B": [[12, -6], [-9, 0], [0, 6]], "escalar": "5/3", "nota": "Primero calcula A - (5/3)B; luego multiplica por [[-3,-1,-5],[-2,0,1]]."},
    65: {"modulo": "matrices", "A": [[5, -6], [-1, 0], [0, 3]], "B": [[-2, 4], [0, 2], [-4, -6]], "escalar": "1/2", "nota": "Primero calcula A - (1/2)B; luego multiplica a la izq. por [[-1,8,-3],[0,10,-4]]."},
    66: {"modulo": "matrices", "A": [[2, -1], [0, 3], [-4, 5]], "B": [[-1, 4], [2, -2], [1, 0]], "escalar": "-2"},
    67: {"modulo": "matrices", "A": [[1, -2], [3, 4], [-1, 2]], "B": [[2, 1], [-3, 0], [5, -4]], "escalar": "3"},
    68: {"modulo": "matrices", "A": [[-1, 0, 2], [1, 3, -2], [0, 2, -3]], "B": [[-2, 0, -3], [2, -2, -1], [3, 1, 0]]},

    # Determinantes (69-76)
    69: {"modulo": "determinantes", "A": [[3, 4, 1], [1, 1, 2], [2, 2, 1]]},
    70: {"modulo": "determinantes", "A": [[1, 0, 0, 3], [0, -1, 0, 4], [2, 3, 0, 0], [1, 5, -2, 6]]},
    71: {"modulo": "determinantes", "A": [[1, 0, -1, 0], [2, 1, 0, -3], [0, -2, 1, 1], [1, 2, 0, -1]]},
    72: {"modulo": "determinantes", "A": [[1, 0, 1, 1], [0, 2, 0, 0], [0, 1, -2, 0], [-1, 0, -2, 1]]},
    73: {"modulo": "determinantes", "A": [[1, 3, 5, 2], [0, -1, 3, 4], [2, 1, 9, 6], [3, 2, 4, 8]]},
    74: {"modulo": "determinantes", "A": [[1, -3, 1, -2], [2, -5, -1, -2], [0, -4, 5, 1], [-3, 10, -6, 8]]},
    75: {"modulo": "determinantes", "A": [[5, -3, 2], [-7, 3, -7], [9, -5, 5]]},
    76: {"modulo": "propiedades", "pestana": "Transposición", "A": [[2, 1, 0], [1, 3, 1], [0, 1, 2]], "B": [[1, 0, 2], [0, 1, 1], [1, 1, 0]]},

    # Matriz inversa (77-89)
    77: {"modulo": "matrices", "A": [[1, -2, -1], [-1, 5, 6], [5, -4, 5]]},
    78: {"modulo": "matrices", "A": [[2, 3, 4], [2, 3, 4], [2, 3, 4]]},
    79: {"modulo": "matrices", "A": [[2, 1, 1], [1, 3, 2], [1, 0, 0]]},
    80: {"modulo": "matrices", "A": [["1/2", "1/2", 0], [0, "1/2", "1/2"], ["1/2", 0, 1]]},
    81: {"modulo": "matrices", "A": [[2, 1, 0], [1, 1, 1], [0, 2, 1]]},
    82: {"modulo": "matrices", "A": [[1, 2, 0], [0, 1, 1], [1, 0, 1]]},
    83: {"modulo": "matrices", "A": [[1, 1, 1], [3, 0, -4], [1, 2, 5]]},
    84: {"modulo": "matrices", "A": [[2, 1, -1], [1, 2, 3], [-1, 1, 2]]},
    85: {"modulo": "matrices", "A": [[1, 2, 3], [2, 3, 4], [3, 1, 2]]},
    86: {"modulo": "matrices", "A": [[1, 0, 1, 2, 1], [2, 1, 0, 1, 1], [1, 2, 1, 0, 1], [0, 1, 2, 1, 2], [1, 0, 1, 1, 1]]},
    87: {"modulo": "matrices", "A": [[1, 1, 2, 2, 1], [2, 0, 1, 0, 1], [1, 1, 0, 0, 1], [1, 1, 0, 1, 0], [2, 0, 1, 1, 1]]},
    88: {"modulo": "matrices", "A": [[0, 1, 1, 1, 0], [1, 1, 0, 1, 0], [1, 1, 1, 1, 1], [1, 0, 1, 2, 1], [1, 0, 1, 0, 0]]},
    89: {"modulo": "matrices", "A": [[1, 0, 0, 0, 0], [2, 1, 0, 0, 0], [1, 1, 1, 0, 0], [0, 1, 2, 1, 0], [1, 0, 1, 1, 3]]},

    # Regla de Cramer (90-95)
    90: {"modulo": "sistemas", "metodo": "Cramer", "A": [[3, -4], [-2, 3]], "b": [15, -12]},
    91: {"modulo": "sistemas", "metodo": "Cramer", "A": [[5, -3], [2, -7]], "b": [-19, -25]},
    92: {"modulo": "sistemas", "metodo": "Cramer", "A": [[2, -4], [4, 12]], "b": [5, 15]},
    93: {"modulo": "sistemas", "metodo": "Cramer", "A": [[2, 1, 1], [3, -2, -3], [8, 2, 5]], "b": [6, 5, 11]},
    94: {"modulo": "sistemas", "metodo": "Cramer", "A": [[2, 2, 1], [1, 2, 1], [-1, 1, 3]], "b": [7, 0, 1]},
    95: {"modulo": "sistemas", "metodo": "Cramer", "A": [[-5, 8, 10], [1, -7, 0], [10, 10, 6]], "b": [-8, -2, 9]},

    # Factorización LU (96-100)
    96:  {"modulo": "lu", "pivoteo": False, "A": [[2, -6, 4], [-4, 8, 0], [0, -4, 6]], "b": [2, -4, 6]},
    97:  {"modulo": "lu", "pivoteo": False, "A": [[3, -7, -2], [-3, 5, 1], [6, -4, 0]], "b": [-7, 5, 2]},
    98:  {"modulo": "lu", "pivoteo": False, "A": [[1, -1, 2], [1, -3, 1], [3, 7, 5]], "b": [0, -5, 7]},
    99:  {"modulo": "lu", "pivoteo": False, "A": [[2, -4, 2], [-4, 5, 2], [6, -9, 1]], "b": [0, 6, 4]},
    100: {"modulo": "lu", "pivoteo": False, "A": [[2, 1, 1], [4, 3, 3], [8, 7, 9]], "b": [4, 10, 24]},

    # ═══════════════════════════════════════════════════════════════════════
    # UNIDAD IV: Métodos Numéricos (101 al 131)
    # ═══════════════════════════════════════════════════════════════════════
    # Notación posicional (101-105)
    101: {"modulo": "metodos_numericos", "pestana": "Notación posicional", "numero": "1101011", "base": "2", "nota": "Inciso a) cargado. Inciso b): 1011100 (base 2)."},
    102: {"modulo": "metodos_numericos", "pestana": "Notación posicional", "numero": "1110101", "base": "2", "nota": "Inciso c) cargado. Inciso d): 1001110 (base 2)."},
    103: {"modulo": "metodos_numericos", "pestana": "Notación posicional", "numero": "1111111", "base": "2", "nota": "Inciso e) cargado. Inciso f): 57203 (base 10)."},
    104: {"modulo": "metodos_numericos", "pestana": "Notación posicional", "numero": "34518", "base": "10", "nota": "Inciso g) cargado. Inciso h): 92406 (base 10)."},
    105: {"modulo": "metodos_numericos", "pestana": "Notación posicional", "numero": "61782", "base": "10", "nota": "Inciso i) cargado. Inciso j): 20145 (base 10)."},

    # Errores numéricos (106-108)
    106: {"modulo": "metodos_numericos", "pestana": "Errores numéricos", "funcion": "x**3", "x": "2.5", "dx": "0.01"},
    107: {"modulo": "metodos_numericos", "pestana": "Errores numéricos", "exacto": "10000", "aprox": "9999", "nota": "Puente cargado (10000 vs 9999). Remache: 10 vs 9."},
    108: {"modulo": "metodos_numericos", "pestana": "Errores numéricos", "exacto": "1.648721", "aprox": "1.5", "nota": "Serie Maclaurin e^0.5: agrega términos hasta εa < 0.05%."},

    # Bisección (109-116)
    109: {"modulo": "metodos_numericos", "pestana": "Bisección", "funcion": "x**3 - 2*x - 5", "a": "2", "b": "3", "tol": "0.000001", "max_iter": "50"},
    110: {"modulo": "metodos_numericos", "pestana": "Bisección", "funcion": "x**3 + x - 1", "a": "0", "b": "1", "tol": "0.000001", "max_iter": "50"},
    111: {"modulo": "metodos_numericos", "pestana": "Bisección", "funcion": "exp(x) - 3*x", "a": "0", "b": "1", "tol": "0.000001", "max_iter": "50"},
    112: {"modulo": "metodos_numericos", "pestana": "Bisección", "funcion": "x**4 - x - 10", "a": "1", "b": "2", "tol": "0.000001", "max_iter": "50"},
    113: {"modulo": "metodos_numericos", "pestana": "Bisección", "funcion": "x**3 - 4*x - 1", "a": "2", "b": "3", "tol": "0.000001", "max_iter": "5"},
    114: {"modulo": "metodos_numericos", "pestana": "Bisección", "funcion": "x**3 - x - 2", "a": "1", "b": "2", "tol": "0.000001", "max_iter": "6"},
    115: {"modulo": "metodos_numericos", "pestana": "Bisección", "funcion": "x**4 - 5*x**2 + 4", "a": "0.6", "b": "1.2", "tol": "0.000001", "max_iter": "6"},
    116: {"modulo": "metodos_numericos", "pestana": "Bisección", "funcion": "x**3 + 4*x**2 - 10", "a": "1", "b": "2", "tol": "0.000001", "max_iter": "6"},

    # Newton-Raphson (117-125)
    117: {"modulo": "metodos_numericos", "pestana": "Newton-Raphson", "funcion": "x**3 - x - 2", "x0": "1.5", "tol": "0.000001", "max_iter": "50"},
    118: {"modulo": "metodos_numericos", "pestana": "Newton-Raphson", "funcion": "x**3 - 2*x - 5", "x0": "2.0", "tol": "0.000001", "max_iter": "50"},
    119: {"modulo": "metodos_numericos", "pestana": "Newton-Raphson", "funcion": "exp(-x) - x", "x0": "0", "tol": "0.000001", "max_iter": "50"},
    120: {"modulo": "metodos_numericos", "pestana": "Newton-Raphson", "funcion": "x**10 - 1", "x0": "1.1", "tol": "0.000001", "max_iter": "50"},
    121: {"modulo": "metodos_numericos", "pestana": "Newton-Raphson", "funcion": "x**5 - 4*x**4 + 5*x**3 - 6*x + 4", "x0": "-1.25", "tol": "0.000001", "max_iter": "50"},
    122: {"modulo": "metodos_numericos", "pestana": "Newton-Raphson", "funcion": "x**3 - 2*x - 5", "x0": "2", "tol": "0.000001", "max_iter": "3"},
    123: {"modulo": "metodos_numericos", "pestana": "Newton-Raphson", "funcion": "cos(x) - x", "x0": "0.5", "tol": "0.000001", "max_iter": "50"},
    124: {"modulo": "metodos_numericos", "pestana": "Newton-Raphson", "funcion": "cos(x) - x", "x0": "1", "tol": "0.0000001", "max_iter": "50"},
    125: {"modulo": "metodos_numericos", "pestana": "Newton-Raphson", "funcion": "x**2 - 5", "x0": "2", "tol": "0.0000001", "max_iter": "50"},

    # Métodos iterativos: Jacobi y Gauss-Seidel (126-131)
    126: {"modulo": "iterativos", "A": [[10, 2, -1], [-3, -6, 2], [1, 1, 5]], "b": [27, "-61.5", "-21.5"], "x0": [0, 0, 0], "tol": "0.05", "max_iter": "50"},
    127: {"modulo": "iterativos", "A": [[10, 2, -1], [-3, -6, 2], [1, 1, 5]], "b": [27, "-61.5", "-21.5"], "x0": [0, 0, 0], "tol": "0.05", "max_iter": "50"},
    128: {"modulo": "iterativos", "A": [[15, -3, -1], [-3, 18, -6], [-4, -1, 12]], "b": [3800, 1200, 2350], "x0": [0, 0, 0], "tol": "0.05", "max_iter": "50"},
    129: {"modulo": "iterativos", "A": [[15, -3, -1], [-3, 18, -6], [-4, -1, 12]], "b": [3800, 1200, 2350], "x0": [0, 0, 0], "tol": "0.05", "max_iter": "50"},
    130: {"modulo": "iterativos", "A": [[4, -1, 1], [4, -8, 1], [-2, 1, 5]], "b": [7, -21, 15], "x0": [0, 0, 0], "tol": "0.01", "max_iter": "50"},
    131: {"modulo": "iterativos", "A": [[4, -1, 1], [4, -8, 1], [-2, 1, 5]], "b": [7, -21, 15], "x0": [0, 0, 0], "tol": "0.01", "max_iter": "50"},
}