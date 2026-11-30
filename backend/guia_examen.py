"""Catálogo paso a paso para consulta rápida de ejercicios (1 al 131)."""

from __future__ import annotations
import re
import unicodedata


def _normalizar(texto: str) -> str:
    """Convierte a minúsculas y elimina tildes para búsqueda tolerante."""
    nfkd = unicodedata.normalize("NFD", texto.lower().strip())
    return "".join(c for c in nfkd if unicodedata.category(c) != "Mn")


CATALOGO_EXERCICIOS: list[dict] = [
    # ── UNIDAD I: Ecuaciones Lineales (1 al 60) ──────────────────────────
    {
        "rango": (1, 11),
        "unidad": "Unidad I — Ecuaciones Lineales",
        "tema": "Sistemas 2×2 y 3×3 / Intersección de rectas",
        "tipo": "Ejercicio",
        "modulo": "Sistemas de ecuaciones",
        "clave_modulo": "sistemas",
        "configurar": (
            "• Ecuaciones: cantidad de filas (2 o 3).\n"
            "• Variables: cantidad de incógnitas (2 o 3).\n"
            "• Pulsa 'Crear tabla'.\n"
            "• Método: selecciona 'Gauss-Jordan'."
        ),
        "donde_poner": (
            "• En las columnas x1, x2, x3...: escribe solo los coeficientes numéricos.\n"
            "• En la columna '= b': pon los números que están después del signo '='.\n"
            "• Si falta una variable en una ecuación, escribe 0."
        ),
        "boton": "Pulsa 'Resolver'.",
        "respuesta_final": "Revisa al final del resultado la comprobación automática Ax = b y el conjunto solución.",
        "keywords": ["sistema", "2x2", "3x3", "rectas", "interseccion", "gauss", "gauss-jordan"],
    },
    {
        "rango": (12, 13),
        "unidad": "Unidad I — Ecuaciones Lineales",
        "tema": "Identificar forma escalonada (REF) vs. escalonada reducida (RREF)",
        "tipo": "Ejercicio",
        "modulo": "Sistemas de ecuaciones",
        "clave_modulo": "sistemas",
        "configurar": "Análisis visual/teórico (opcionalmente puedes ingresar la matriz para comparar su RREF).",
        "donde_poner": (
            "Revisa los pivotes (primer número ≠ 0 de cada fila):\n"
            "• Solo ceros DEBAJO del pivote → Escalonada (REF).\n"
            "• Pivote = 1 y ceros ARRIBA Y ABAJO → Escalonada reducida (RREF)."
        ),
        "boton": "No requiere botón (análisis directo).",
        "respuesta_final": "Verifica las 3 condiciones: filas nulas abajo, pivotes en escalera hacia la derecha y, para RREF, pivotes iguales a 1 con ceros arriba y abajo.",
        "keywords": ["escalonada", "reducida", "ref", "rref", "pivote", "pivotes"],
    },
    {
        "rango": (14, 27),
        "unidad": "Unidad I — Ecuaciones Lineales",
        "tema": "RREF, posiciones pivote, variables libres y solución paramétrica",
        "tipo": "Ejercicio",
        "modulo": "Sistemas de ecuaciones",
        "clave_modulo": "sistemas",
        "configurar": (
            "• Si es un sistema: pon Ecuaciones y Variables normales → 'Crear tabla'.\n"
            "• Si es solo una matriz (ej. #14 y #15): pon Variables = columnas totales y deja '= b' en 0.\n"
            "• Método: selecciona 'Gauss-Jordan'."
        ),
        "donde_poner": (
            "• Llena cada fila de la matriz en x1, x2, x3...\n"
            "• Si es matriz aumentada, la última columna va en '= b'."
        ),
        "boton": "Pulsa 'Resolver'.",
        "respuesta_final": "Columnas pivote = variables básicas; columnas sin pivote = variables libres. Reporta la forma paramétrica y consistencia.",
        "keywords": ["rref", "pivotes", "variables libres", "parametrica", "solucion general", "basicas"],
    },
    {
        "rango": (28, 30),
        "unidad": "Unidad I — Ecuaciones Lineales",
        "tema": "Forma matricial Ax = b",
        "tipo": "Ejercicio",
        "modulo": "Sistemas de ecuaciones",
        "clave_modulo": "sistemas",
        "configurar": (
            "• Pon Ecuaciones y Variables → 'Crear tabla'.\n"
            "• Método: 'Gauss-Jordan' (si además se pide resolver)."
        ),
        "donde_poner": (
            "• Identifica explícitamente:\n"
            "  A = matriz de coeficientes\n"
            "  x = vector columna de incógnitas\n"
            "  b = vector columna de constantes.\n"
            "• En la tabla: coeficientes en x1, x2... y constantes en '= b'."
        ),
        "boton": "Pulsa 'Resolver' (si pide solución).",
        "respuesta_final": "Verifica las dimensiones: A(m×n), x(n×1) y b(m×1).",
        "keywords": ["forma matricial", "ax=b", "coeficientes", "incognitas"],
    },
    {
        "rango": (31, 33),
        "unidad": "Unidad I — Ecuaciones Lineales",
        "tema": "Producto matriz-vector Av y combinación lineal",
        "tipo": "Ejercicio",
        "modulo": "Operaciones con matrices",
        "clave_modulo": "matrices",
        "configurar": (
            "• Matriz A → Filas: 3, Columnas: 3.\n"
            "• Matriz B (vector v) → Filas: 3, Columnas: 1.\n"
            "• Ignora 'Escalar k'.\n"
            "• Pulsa 'Crear tablas'."
        ),
        "donde_poner": (
            "• En 'Matriz A': copia la matriz 3×3.\n"
            "• En 'Matriz B': pon las 3 componentes del vector v de arriba hacia abajo (en columna)."
        ),
        "boton": "En la sección Operación, pulsa '4. Producto'.",
        "respuesta_final": "Sí es combinación lineal de las columnas de A, porque Av = v1(col 1) + v2(col 2) + v3(col 3).",
        "keywords": ["producto", "av", "matriz vector", "combinacion lineal", "columnas"],
    },
    {
        "rango": (34, 34),
        "unidad": "Unidad I — Ecuaciones Lineales",
        "tema": "Suma y resta escalar de vectores",
        "tipo": "Ejercicio",
        "modulo": "Operaciones con vectores",
        "clave_modulo": "operaciones_vectores",
        "configurar": (
            "• Componentes: 2.\n"
            "• Vectores: 2.\n"
            "• Crea la tabla de vectores."
        ),
        "donde_poner": (
            "• Pon el primer vector en v1 y el segundo en v2.\n"
            "• Para multiplicar por un número, escribe el número en 'Escalar c'."
        ),
        "boton": "Pulsa 'v1 + v2' para la suma; usa 'c · v1' y resta (o hazlo en Operaciones con matrices como 2×1).",
        "respuesta_final": "Ambos vectores pertenecen a R² y se operan componente a componente.",
        "keywords": ["vectores", "suma", "resta", "escalar"],
    },
    {
        "rango": (35, 38),
        "unidad": "Unidad I — Ecuaciones Lineales",
        "tema": "Ecuación vectorial ↔ sistema lineal / Sistemas homogéneos",
        "tipo": "Ejercicio",
        "modulo": "Sistemas de ecuaciones",
        "clave_modulo": "sistemas",
        "configurar": (
            "• Ecuaciones: cantidad de componentes de cada vector.\n"
            "• Variables: cantidad de vectores a la izquierda del '='.\n"
            "• Pulsa 'Crear tabla' y elige 'Gauss-Jordan'."
        ),
        "donde_poner": (
            "• Cada vector va en VERTICAL (como una COLUMNA: v1 en x1, v2 en x2, etc.).\n"
            "• El vector después del '=' va en la columna '= b' (todo ceros si es homogéneo)."
        ),
        "boton": "Pulsa 'Resolver'.",
        "respuesta_final": "En homogéneos (Ax = 0): si existe al menos una variable libre, hay infinitas soluciones no triviales.",
        "keywords": ["ecuacion vectorial", "homogeneo", "trivial", "no trivial", "columnas"],
    },
    {
        "rango": (39, 42),
        "unidad": "Unidad I — Ecuaciones Lineales",
        "tema": "¿Es b combinación lineal de los vectores? (Pertenencia al Gen/Span)",
        "tipo": "Ejercicio",
        "modulo": "Operaciones con vectores",
        "clave_modulo": "operaciones_vectores",
        "configurar": (
            "• Componentes: dimensión de los vectores (ej. 3).\n"
            "• Vectores: cuántos vectores generadores hay (sin contar a b).\n"
            "• Crea las tablas."
        ),
        "donde_poner": (
            "• Ingresa los vectores del conjunto en v1, v2, v3...\n"
            "• Ingresa el vector objetivo en el campo 'b'."
        ),
        "boton": "Pulsa '¿b es combinación lineal?'.",
        "respuesta_final": "Si el sistema [v1 v2 ... | b] es consistente, b pertenece al generado (Span) y la solución da los escalares.",
        "keywords": ["combinacion lineal", "span", "generado", "gen", "vector objetivo"],
    },
    {
        "rango": (43, 43),
        "unidad": "Unidad I — Ecuaciones Lineales",
        "tema": "Hallar parámetro h para que b esté en el Gen (con letra)",
        "tipo": "Ejercicio",
        "modulo": "Sistemas de ecuaciones",
        "clave_modulo": "sistemas",
        "configurar": "Nota: el módulo solo acepta valores numéricos, no el parámetro 'h'. Reduce simbólicamente primero.",
        "donde_poner": (
            "• Arma [v1  v2  ... | b] con el parámetro h en b y escalona por filas.\n"
            "• Para comprobar tu valor de h: sustitúyelo por número en Sistemas de ecuaciones."
        ),
        "boton": "Tras sustituir el valor numérico de h, pulsa 'Resolver' (Gauss-Jordan) para verificar consistencia.",
        "respuesta_final": "Para que esté en el Gen, la fila de ceros a la izquierda debe igualarse a 0 a la derecha (evitar 0 = k ≠ 0).",
        "keywords": ["parametro", "h", "gen", "span", "letra", "consistencia"],
    },
    {
        "rango": (44, 48),
        "unidad": "Unidad I — Ecuaciones Lineales",
        "tema": "Independencia lineal de vectores y polinomios (#46)",
        "tipo": "Ejercicio",
        "modulo": "Independencia lineal",
        "clave_modulo": "vectores",
        "configurar": (
            "• Cantidad de vectores: cuántos vectores/polinomios hay.\n"
            "• Componentes: dimensión de cada vector (para #46 de grado 2, pon 3).\n"
            "• Crea la tabla."
        ),
        "donde_poner": (
            "• Llena cada vector como una columna.\n"
            "• Para #46 (polinomios): convierte a coeficientes [1, x, x²].\n"
            "  Ejemplo: x - 2x² → [0, 1, -2]."
        ),
        "boton": "Pulsa 'Analizar'.",
        "respuesta_final": "Son L.I. si y solo si Ax = 0 tiene únicamente la solución trivial (sin variables libres).",
        "keywords": ["independencia lineal", "dependiente", "li", "ld", "polinomios", "46"],
    },
    {
        "rango": (49, 49),
        "unidad": "Unidad I — Ecuaciones Lineales",
        "tema": "Intersección de 2 planos en R³",
        "tipo": "Ejercicio",
        "modulo": "Sistemas de ecuaciones",
        "clave_modulo": "sistemas",
        "configurar": (
            "• Ecuaciones: 2.\n"
            "• Variables: 3 (x, y, z).\n"
            "• Pulsa 'Crear tabla' y elige 'Gauss-Jordan'."
        ),
        "donde_poner": (
            "• Fila 1: coeficientes (x, y, z) del primer plano y su constante en '= b'.\n"
            "• Fila 2: coeficientes (x, y, z) del segundo plano y su constante en '= b'."
        ),
        "boton": "Pulsa 'Resolver'.",
        "respuesta_final": "Al quedar 1 variable libre (ej. z = t), la intersección de los dos planos es una recta en R³ en forma paramétrica.",
        "keywords": ["planos", "interseccion", "recta", "r3", "parametrica"],
    },
    {
        "rango": (50, 60),
        "unidad": "Unidad I — Ecuaciones Lineales",
        "tema": "Problemas aplicados (minas, química 51-55, tráfico 56, cereales, economía 58, fábrica, inversión)",
        "tipo": "Problema",
        "modulo": "Sistemas de ecuaciones",
        "clave_modulo": "sistemas",
        "configurar": (
            "• Plantea primero las variables y ecuaciones del problema.\n"
            "• Cuenta Ecuaciones y Variables → 'Crear tabla'.\n"
            "• Método: 'Gauss-Jordan'."
        ),
        "donde_poner": (
            "• #51-55 (Química): pasa todo a la izquierda igualado a 0 ('= b' todo en 0).\n"
            "• #56 (Tráfico): en cada nodo plantea Entradas = Salidas, variables a la izquierda y constantes en '= b'.\n"
            "• #58 (Economía): usa (I - C)p = 0 ('= b' en 0)."
        ),
        "boton": "Pulsa 'Resolver'.",
        "respuesta_final": "En química asigna a la variable libre el menor entero que elimine fracciones; interpreta el resultado con unidades y verifica Ax = b.",
        "keywords": ["problema", "aplicado", "quimica", "balanceo", "trafico", "flujo", "economia", "minas", "cereales", "fabrica", "inversion"],
    },

    # ── UNIDAD II: Álgebra de Matrices y Determinantes (61 al 100) ───────
    {
        "rango": (61, 63),
        "unidad": "Unidad II — Álgebra de Matrices y Determinantes",
        "tema": "Propiedad distributiva A(u + v) = Au + Av",
        "tipo": "Ejercicio",
        "modulo": "Propiedades de matrices",
        "clave_modulo": "propiedades",
        "configurar": (
            "• Abre la pestaña 'Linealidad'.\n"
            "• Pon las filas y columnas de la matriz A y crea las tablas."
        ),
        "donde_poner": (
            "• Llena la tabla de Matriz A.\n"
            "• Llena el vector u y el vector v en sus columnas correspondientes."
        ),
        "boton": "Pulsa 'Verificar linealidad'.",
        "respuesta_final": "Se comprueba la igualdad comparando A(u + v) con Au + Av entrada por entrada.",
        "keywords": ["distributiva", "linealidad", "propiedades", "au+av", "a(u+v)"],
    },
    {
        "rango": (64, 65),
        "unidad": "Unidad II — Álgebra de Matrices y Determinantes",
        "tema": "Operaciones combinadas con matrices (resta escalar + producto)",
        "tipo": "Ejercicio",
        "modulo": "Operaciones con matrices",
        "clave_modulo": "matrices",
        "configurar": (
            "• Resuelve en 2 pasos (primero el paréntesis, luego el producto).\n"
            "• Pon dimensiones de las matrices del paréntesis → 'Crear tablas'."
        ),
        "donde_poner": (
            "• Paso 1: pon las matrices del paréntesis en Matriz A y Matriz B (y el número en 'Escalar k' si aplica).\n"
            "• Paso 2: copia el resultado (Copiar resultado / pégalo en A o B) y pon la matriz que multiplica en la otra tabla."
        ),
        "boton": "Paso 1: '3. Escalar' y '2. Resta'.  |  Paso 2: '4. Producto'.",
        "respuesta_final": "Verifica compatibilidad de dimensiones en cada paso y presenta la matriz resultante final.",
        "keywords": ["operaciones", "combinadas", "resta", "escalar", "producto", "matrices"],
    },
    {
        "rango": (66, 67),
        "unidad": "Unidad II — Álgebra de Matrices y Determinantes",
        "tema": "Propiedad de transpuesta (r(A + B))^T = r(A^T + B^T)",
        "tipo": "Ejercicio",
        "modulo": "Operaciones con matrices",
        "clave_modulo": "matrices",
        "configurar": (
            "• Pon dimensiones de A y B → 'Crear tablas'.\n"
            "• Escribe el valor de r en 'Escalar k'."
        ),
        "donde_poner": (
            "• Llena Matriz A y Matriz B.\n"
            "• Lado izquierdo: calcula A+B, pega el resultado en A, multiplica por k y transpone.\n"
            "• Lado derecho: calcula A^T y B^T, súmalas y multiplica por k."
        ),
        "boton": "Usa '1. Suma', '3. Escalar' y '5. Transpuesta' para comprobar ambos lados.",
        "respuesta_final": "Ambos lados producen la misma matriz (la transpuesta intercambia filas por columnas).",
        "keywords": ["transpuesta", "propiedad", "suma", "escalar"],
    },
    {
        "rango": (68, 68),
        "unidad": "Unidad II — Álgebra de Matrices y Determinantes",
        "tema": "Calcular A^T - AB y AB - B^T",
        "tipo": "Ejercicio",
        "modulo": "Operaciones con matrices",
        "clave_modulo": "matrices",
        "configurar": "• Configura filas y columnas de A y B → 'Crear tablas'.",
        "donde_poner": (
            "• Llena Matriz A y Matriz B.\n"
            "• Anota o copia primero el resultado de AB y las transpuestas A^T, B^T.\n"
            "• Luego pon los dos resultados en A y B para restarlos en el orden exacto."
        ),
        "boton": "1) '4. Producto' (AB)  →  2) '5. Transpuesta'  →  3) '2. Resta'.",
        "respuesta_final": "Cuida el orden en la resta (A^T - AB ≠ AB - A^T) y en el producto (AB ≠ BA).",
        "keywords": ["transpuesta", "producto", "resta", "ab"],
    },
    {
        "rango": (69, 76),
        "unidad": "Unidad II — Álgebra de Matrices y Determinantes",
        "tema": "Determinantes 3×3 y 4×4, independencia (#75) y det(AB) (#76)",
        "tipo": "Ejercicio",
        "modulo": "Determinantes",
        "clave_modulo": "determinantes",
        "configurar": (
            "• #69-74: selecciona tamaño n (3 o 4) → 'Crear tabla'.\n"
            "• #75: tamaño n = 3.\n"
            "• #76: abre 'Propiedades de matrices' → pestaña 'Producto' (o calcula det(A), det(B) y det(AB))."
        ),
        "donde_poner": (
            "• #69-74: copia la matriz A.\n"
            "• #75: coloca los 3 vectores en VERTICAL como columnas de A."
        ),
        "boton": "Pulsa 'Calcular determinante'.",
        "respuesta_final": "Si det(A) ≠ 0, la matriz es invertible y (#75) los vectores son linealmente independientes.",
        "keywords": ["determinante", "determinantes", "sarrus", "cofactores", "det(ab)", "3x3", "4x4"],
    },
    {
        "rango": (77, 89),
        "unidad": "Unidad II — Álgebra de Matrices y Determinantes",
        "tema": "Matriz inversa (3×3 y 5×5): Gauss-Jordan y Adjunta",
        "tipo": "Ejercicio",
        "modulo": "Operaciones con matrices",
        "clave_modulo": "matrices",
        "configurar": (
            "• Matriz A → Filas: 3 (o 5), Columnas: 3 (o 5).\n"
            "• Ignora Matriz B y Escalar k.\n"
            "• Pulsa 'Crear tablas'."
        ),
        "donde_poner": "• Llena únicamente 'Matriz A' con los valores del ejercicio.",
        "boton": (
            "1) Primero pulsa '6. Determinante' (para confirmar det ≠ 0).\n"
            "2) Para #77, #79 y #86-89: pulsa '7. Inversa G-J'.\n"
            "3) Para #80-85: pulsa '8. Inversa adjunta'."
        ),
        "respuesta_final": "Presenta A⁻¹ junto con la verificación automática A · A⁻¹ = I.",
        "keywords": ["inversa", "adjunta", "cofactores", "gauss-jordan", "invertible", "5x5"],
    },
    {
        "rango": (90, 95),
        "unidad": "Unidad II — Álgebra de Matrices y Determinantes",
        "tema": "Regla de Cramer",
        "tipo": "Ejercicio",
        "modulo": "Sistemas de ecuaciones",
        "clave_modulo": "sistemas",
        "configurar": (
            "• Ecuaciones = Variables (2×2 o 3×3) → 'Crear tabla'.\n"
            "• Método: selecciona el botón 'Cramer'."
        ),
        "donde_poner": (
            "• Coeficientes en x1, x2, x3.\n"
            "• Términos independientes en '= b'."
        ),
        "boton": "Pulsa 'Resolver'.",
        "respuesta_final": "Aplica porque A es cuadrada y det(A) ≠ 0; reporta det(A) y cada xi = det(Ai) / det(A).",
        "keywords": ["cramer", "regla de cramer", "determinantes", "sistema"],
    },
    {
        "rango": (96, 100),
        "unidad": "Unidad II — Álgebra de Matrices y Determinantes",
        "tema": "Factorización LU (A = LU)",
        "tipo": "Ejercicio",
        "modulo": "Factorización LU",
        "clave_modulo": "lu",
        "configurar": (
            "• Selecciona tamaño n → 'Crear tabla'.\n"
            "• Elige la opción 'Sin pivoteo (A = LU)'."
        ),
        "donde_poner": (
            "• Llena la matriz A de coeficientes.\n"
            "• Llena el vector b."
        ),
        "boton": "Pulsa 'Factorizar y resolver'.",
        "respuesta_final": "Reporta L (triangular inferior con 1s en diagonal), U (triangular superior), y de Ly = b y x de Ux = y.",
        "keywords": ["lu", "factorizacion", "pivoteo", "ly=b", "ux=y", "triangular"],
    },

    # ── UNIDAD IV: Métodos Numéricos (101 al 131) ────────────────────────
    {
        "rango": (101, 105),
        "unidad": "Unidad IV — Métodos Numéricos",
        "tema": "Notación posicional: binario a decimal y descomposición base 10",
        "tipo": "Ejercicio",
        "modulo": "Métodos numéricos",
        "clave_modulo": "metodos_numericos",
        "configurar": "• Abre la pestaña 'Notación posicional'.",
        "donde_poner": (
            "• Ingresa el número exacto.\n"
            "• Selecciona Base 2 (binario) o Base 10 (descomposición decimal)."
        ),
        "boton": "Pulsa el botón de convertir / descomponer.",
        "respuesta_final": "Cada dígito se multiplica por la base elevada a su posición (positivas a la izquierda, negativas tras el punto).",
        "keywords": ["binario", "decimal", "posicional", "base 2", "base 10", "potencias"],
    },
    {
        "rango": (106, 108),
        "unidad": "Unidad IV — Métodos Numéricos",
        "tema": "Errores numéricos (propagación, puente/remache, Maclaurin e^0.5)",
        "tipo": "Ejercicio",
        "modulo": "Métodos numéricos",
        "clave_modulo": "metodos_numericos",
        "configurar": "• Abre la pestaña 'Errores numéricos'.",
        "donde_poner": (
            "• Para error absoluto/relativo: ingresa Valor verdadero y Valor aproximado.\n"
            "• Para propagación: ingresa f(x), el valor x y su incertidumbre Δx."
        ),
        "boton": "Pulsa 'Calcular'.",
        "respuesta_final": "Reporta error verdadero (Et), error relativo porcentual (εt %) o propagación Δf ≈ |f'(x)|·Δx según corresponda.",
        "keywords": ["error", "errores", "propagacion", "maclaurin", "puente", "remache", "truncamiento", "redondeo"],
    },
    {
        "rango": (109, 116),
        "unidad": "Unidad IV — Métodos Numéricos",
        "tema": "Método de Bisección",
        "tipo": "Ejercicio",
        "modulo": "Métodos numéricos",
        "clave_modulo": "metodos_numericos",
        "configurar": (
            "• Abre la pestaña 'Bisección'.\n"
            "• En 'Tolerancia absoluta' pon 0.000001 (para ver toda la tabla de iteraciones)."
        ),
        "donde_poner": (
            "• En f(x): usa sintaxis Python → potencias con ** (x**3), multiplicar con * (2*x), exp(x), cos(x).\n"
            "• En a y b: pon los extremos del intervalo."
        ),
        "boton": "Pulsa 'Calcular' y luego abre la pestaña 'Iteraciones'.",
        "respuesta_final": "Verifica cambio de signo f(a)·f(b) < 0 y toma la fila donde εa (%) < εs (o iter. 5 en #113; máx. 6 en #114-116).",
        "keywords": ["biseccion", "raiz", "intervalo", "tolerancia", "iteraciones", "bolzano"],
    },
    {
        "rango": (117, 125),
        "unidad": "Unidad IV — Métodos Numéricos",
        "tema": "Método de Newton-Raphson",
        "tipo": "Ejercicio",
        "modulo": "Métodos numéricos",
        "clave_modulo": "metodos_numericos",
        "configurar": (
            "• Abre la pestaña 'Newton-Raphson'.\n"
            "• En tolerancia pon 0.000001 para ver toda la tabla."
        ),
        "donde_poner": (
            "• En f(x): sintaxis Python (ej. cos(x) - x, exp(-x) - x, x**3 - 2*x - 5).\n"
            "• En x0: escribe el valor inicial."
        ),
        "boton": "Pulsa 'Calcular' y revisa la pestaña 'Iteraciones'.",
        "respuesta_final": "Toma la fila donde εa (%) < εs (o iteración 3 en #122), verificando f'(x) ≠ 0.",
        "keywords": ["newton", "raphson", "newton-raphson", "derivada", "x0", "raiz"],
    },
    {
        "rango": (126, 131),
        "unidad": "Unidad IV — Métodos Numéricos",
        "tema": "Métodos iterativos: Jacobi y Gauss-Seidel",
        "tipo": "Ejercicio",
        "modulo": "Jacobi y Gauss-Seidel",
        "clave_modulo": "iterativos",
        "configurar": (
            "• Tamaño n = 3 → 'Crear tabla'.\n"
            "• Reordenamiento: selecciona 'No reordenar' (del 126 al 131 ya son diagonalmente dominantes)."
        ),
        "donde_poner": (
            "• Llena la matriz A y el vector b.\n"
            "• En vector inicial x(0): deja (0, 0, 0)."
        ),
        "boton": "Pulsa 'Resolver con ambos métodos'.",
        "respuesta_final": "Usa la fila donde todos los εa < 5% (#126-129) o < 1% (#130-131); la dominancia diagonal estricta garantiza convergencia.",
        "keywords": ["jacobi", "gauss-seidel", "seidel", "iterativo", "iterativos", "dominante", "convergencia"],
    },
]


def buscar_ejercicios(consulta: str) -> list[dict]:
    """Busca ejercicios por número (1-131) o por palabra clave."""
    texto = consulta.strip()
    if not texto:
        return CATALOGO_EXERCICIOS

    # 1. ¿Buscó un número de ejercicio (ej. "64", "#64", "ej 64")?
    match_num = re.search(r"\b(\d{1,3})\b", texto)
    if match_num and len(re.sub(r"[#\s]|ej(ercicio)?\.?", "", texto.lower())) <= 3:
        num = int(match_num.group(1))
        resultados = []
        for item in CATALOGO_EXERCICIOS:
            ini, fin = item["rango"]
            if ini <= num <= fin:
                copia = dict(item)
                copia["numero_buscado"] = num
                resultados.append(copia)
        return resultados

    # 2. Búsqueda por palabras clave / tema / módulo
    palabras = _normalizar(texto).split()
    resultados = []
    for item in CATALOGO_EXERCICIOS:
        campos = " ".join([
            item["unidad"],
            item["tema"],
            item["modulo"],
            item["configurar"],
            item["donde_poner"],
            item["boton"],
            item["respuesta_final"],
            " ".join(item["keywords"]),
            f"{item['rango'][0]} {item['rango'][1]}",
        ])
        normalizado = _normalizar(campos)
        if all(p in normalizado for p in palabras):
            resultados.append(item)

    return resultados