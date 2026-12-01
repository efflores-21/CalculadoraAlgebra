"""
Datos listos de los 131 ejercicios de la «Guía de ejercicios · Examen Final III Corte».

Para cada número: qué módulo abrir, qué valores cargar en las casillas (una o varias
«cargas» si el ejercicio tiene partes o pasos), qué botón pulsar y qué copiar en el papel.
La interfaz (modulos/cargador_examen.py) usa estos datos; aquí no hay nada de pantalla.
Autores: Grupo 6 (Franklin Callejas, Daniella Rocha, Elías Flores, Daris Mayorga, Yaritza Reyes).
"""

from fractions import Fraction

from backend.matriz import formatear_valor, subindice
from backend.operaciones_matriciales import multiplicar_escalar_matriz, multiplicar_matrices, resta_matrices, transponer_matriz

EJERCICIOS = {}


# ---------------------------------------------------------------- utilidades de texto
def _x(j):
    return f"x{subindice(j + 1)}"


def _termino(coef, j, primero):
    """Un término «+ 3x₂» de una ecuación (omite los coeficientes 0)."""
    valor = Fraction(coef)
    signo = "−" if valor < 0 else "+"
    magnitud = abs(valor)
    texto = _x(j) if magnitud == 1 else f"{formatear_valor(magnitud)}{_x(j)}"
    if primero:
        return ("−" if valor < 0 else "") + texto
    return f" {signo} {texto}"


def ecuaciones(A, b):
    """Escribe el sistema como ecuaciones: x₁ + 2x₂ = 3."""
    lineas = []
    for fila, bi in zip(A, b):
        partes, primero = "", True
        for j, coef in enumerate(fila):
            if Fraction(coef) != 0:
                partes += _termino(coef, j, primero)
                primero = False
        lineas.append(f"   {partes or '0'} = {formatear_valor(Fraction(bi))}")
    return "\n".join(lineas)


def matriz_texto(M, b=None):
    """Matriz (o matriz aumentada [M | b]) alineada para copiar en el papel."""
    filas = [[formatear_valor(Fraction(v)) for v in fila] for fila in M]
    anchos = [max(len(f[j]) for f in filas) for j in range(len(filas[0]))]
    salida = []
    for i, fila in enumerate(filas):
        texto = "  ".join(v.rjust(anchos[j]) for j, v in enumerate(fila))
        if b is not None:
            texto += f" │ {formatear_valor(Fraction(b[i]))}"
        salida.append(f"   [ {texto} ]")
    return "\n".join(salida)


def vector_texto(v):
    return "(" + ", ".join(formatear_valor(Fraction(c)) for c in v) + ")"


def _columnas(A):
    return [[fila[j] for fila in A] for j in range(len(A[0]))]


def _F(M):
    return [[Fraction(v) for v in fila] for fila in M]


def _texto_fracciones(M):
    return [[formatear_valor(v) for v in fila] for fila in M]


# ---------------------------------------------------------------- constructores de cargas
def sistema(A, b, metodo="Gauss-Jordan", etiqueta="Cargar sistema"):
    return {"tipo": "sistema", "A": A, "b": b, "metodo": metodo, "etiqueta": etiqueta}


def matrices(A, B=None, C=None, k=None, operacion="", etiqueta="Cargar matrices"):
    return {"tipo": "matrices", "A": A, "B": B, "C": C, "k": k, "operacion": operacion, "etiqueta": etiqueta}


def determinante(A, etiqueta="Cargar matriz"):
    return {"tipo": "determinante", "A": A, "etiqueta": etiqueta}


def lu(A, b, etiqueta="Cargar sistema"):
    return {"tipo": "lu", "A": A, "b": b, "etiqueta": etiqueta}


def independencia(vectores, etiqueta="Cargar vectores"):
    return {"tipo": "independencia", "vectores": vectores, "etiqueta": etiqueta}


def combinacion(vectores, b, etiqueta="Cargar vectores y b"):
    return {"tipo": "combinacion", "vectores": vectores, "b": b, "etiqueta": etiqueta}


def vectores_op(u, v, operacion, etiqueta):
    return {"tipo": "vectores_op", "u": u, "v": v, "operacion": operacion, "etiqueta": etiqueta}


def linealidad(A, u, v, c=1, etiqueta="Cargar A, u y v"):
    return {"tipo": "linealidad", "A": A, "u": u, "v": v, "c": c, "etiqueta": etiqueta}


def transposicion(teorema, A, B, c, etiqueta="Cargar A, B y r"):
    return {"tipo": "transposicion", "teorema": teorema, "A": A, "B": B, "c": c, "etiqueta": etiqueta}


def inv_det(teorema, A, B, etiqueta="Cargar A y B"):
    return {"tipo": "inv_det", "teorema": teorema, "A": A, "B": B, "etiqueta": etiqueta}


def biseccion(f, a, b, tol, maximo=100, etiqueta="Cargar función e intervalo"):
    return {"tipo": "biseccion", "f": f, "a": a, "b": b, "tol": tol, "max": maximo, "etiqueta": etiqueta}


def newton(f, x0, tol, maximo=100, etiqueta="Cargar función y x₀"):
    return {"tipo": "newton", "f": f, "x0": x0, "tol": tol, "max": maximo, "etiqueta": etiqueta}


def binario(texto, etiqueta):
    return {"tipo": "binario", "valor": texto, "etiqueta": etiqueta}


def decimal(texto, etiqueta):
    return {"tipo": "decimal", "valor": texto, "etiqueta": etiqueta}


def errores(verdadero, aproximado, etiqueta):
    return {"tipo": "errores", "verdadero": verdadero, "aproximado": aproximado, "etiqueta": etiqueta}


def propagacion(f, x, dx, etiqueta="Cargar f, x y Δx"):
    return {"tipo": "propagacion", "f": f, "x": x, "dx": dx, "etiqueta": etiqueta}


def serie(x, tol, verdadero, etiqueta="Cargar x, εs y valor verdadero"):
    return {"tipo": "serie", "x": x, "tol": tol, "verdadero": verdadero, "etiqueta": etiqueta}


def iterativo(A, b, tol, metodo, etiqueta="Cargar sistema"):
    return {"tipo": "iterativo", "A": A, "b": b, "tol": tol, "metodo": metodo, "etiqueta": etiqueta}


def _ej(numero, modulo, cargas, boton, papel, tipo="Ejercicio"):
    EJERCICIOS[numero] = {"numero": numero, "modulo": modulo, "cargas": cargas, "boton": boton,
                          "papel": papel.strip("\n"), "tipo": tipo}


GJ = "Pulsa «Resolver» (método Gauss-Jordan ya seleccionado)."


def _sistema_simple(numero, A, b, consigna, metodo="Gauss-Jordan", boton=GJ):
    papel = (f"{consigna}\n\nSistema:\n{ecuaciones(A, b)}\n\nMatriz aumentada [A | b]:\n{matriz_texto(A, b)}\n\n"
             "Copia del resultado: la forma escalonada reducida, el tipo de sistema y la solución, "
             "y la comprobación Ax = b.")
    _ej(numero, "sistemas", [sistema(A, b, metodo)], boton, papel)


# ================================================================ UNIDAD I (1–60)
for n, A, b in [
    (1, [[1, 2, 1], [4, -2, -1], [2, -1, 3]], [-6, -4, 19]),
    (2, [[1, 2, -3], [3, 1, -1], [2, -3, -4]], [16, 1, 3]),
]:
    _sistema_simple(n, A, b, "Resolver por operaciones elementales por filas y verificar.")

for n, A, b in [
    (3, [[2, 3, 1], [5, 3, 4], [1, 1, -1]], [1, 2, 1]),
    (4, [[3, 1, -1], [1, -1, 2], [2, 1, 1]], [1, 3, 2]),
    (5, [[2, 1, 1], [1, -1, 2], [3, 1, -1]], [2, 4, 1]),
    (6, [[2, -1, 1], [1, 1, 1], [1, 2, -1]], [3, 6, 2]),
    (7, [[1, 2, -1], [2, 4, -2], [1, -1, 1]], [3, 5, 2]),
]:
    _sistema_simple(n, A, b, "Decir si es consistente o inconsistente (solución única, infinitas o ninguna) "
                             "y resolver por filas.")

for n, A, b in [(8, [[1, 5], [-2, -7]], [7, -5]), (9, [[3, 6], [5, 7]], [-3, 10])]:
    _sistema_simple(n, A, b, "Resolver con operaciones de fila sobre la matriz aumentada.")

_sistema_simple(10, [[1, 2], [3, -2]], [-13, 1], "Punto de intersección de las rectas = solución del sistema.")
_sistema_simple(11, [[1, 2], [1, -1]], [4, 1], "Punto de intersección de las rectas x₁ + 2x₂ = 4 y x₁ − x₂ = 1 "
                                               "(compáralo con la figura).")

_ej(12, "sistemas", [], "No hace falta botón: es análisis de la forma de cada matriz.", """
Reglas: ESCALONADA (REF): filas de ceros abajo y cada pivote a la derecha del de arriba, con ceros debajo.
REDUCIDA (RREF): además cada pivote vale 1 y tiene ceros ARRIBA y abajo.

a) Reducida (RREF): pivotes 1 en las columnas 1, 2 y 3, con ceros arriba y abajo.
b) Reducida (RREF): pivotes 1 en las columnas 1, 2 y 4; la columna 3 no es pivote (puede tener cualquier número).
c) NO es escalonada: hay una fila de ceros (fila 3) encima de una fila con pivote (fila 4).
d) Escalonada, pero NO reducida: los pivotes 2, 3 y 4 no valen 1 y hay números encima de los pivotes.
e) Escalonada, pero NO reducida: hay números distintos de 0 encima de los pivotes (columnas 3 y 5).
""")
_ej(13, "sistemas", [], "No hace falta botón: es análisis de la forma de cada matriz.", """
Reglas: ESCALONADA (REF): filas de ceros abajo y pivotes en escalera, con ceros debajo.
REDUCIDA (RREF): además cada pivote vale 1 y tiene ceros arriba y abajo.

a) Reducida (RREF): pivotes 1 en las columnas 1 y 2; la columna 3 no es pivote y la fila de ceros está abajo.
b) Escalonada, pero NO reducida: el pivote de la fila 2 vale 2 (debería ser 1).
c) NO es escalonada: la fila de ceros está ARRIBA de filas con pivote.
""")

for n, M in [(14, [[1, 2, 4, 8], [2, 4, 6, 8], [3, 6, 9, 12]]), (15, [[1, 2, 4, 5], [2, 4, 5, 4], [4, 5, 4, 2]])]:
    A, b = [fila[:-1] for fila in M], [fila[-1] for fila in M]
    _ej(n, "sistemas", [sistema(A, b)], GJ, f"""
Reducir por filas la matriz hasta la forma escalonada reducida.
(Se carga como matriz aumentada: la última columna va en «= b»; así la calculadora reduce la matriz completa.)

Matriz original:
{matriz_texto(M)}

En el papel: encierra los pivotes en la matriz original y en la reducida, e indica las columnas pivote
(las columnas donde la forma reducida tiene un 1 pivote).
""")

_ej(16, "sistemas", [sistema([[1, -3, -5], [0, 1, 1]], [0, 3])], GJ, f"""
Solución general del sistema con matriz aumentada:
{matriz_texto([[1, -3, -5], [0, 1, 1]], [0, 3])}

Sistema:
{ecuaciones([[1, -3, -5], [0, 1, 1]], [0, 3])}

Copia de la calculadora la solución general: variables básicas en función de la variable libre x₃.
""")

PARAMETRICOS = {
    17: ([[0, 0, 0, 1, 1], [1, 2, 3, 4, 5], [0, 1, 1, 1, 1], [0, 0, 1, 2, 3]], [2, 10, 3, 4]),
    18: ([[1, 1, 1, 1, 1], [1, 1, 1, 1, 1], [0, 0, 1, 2, 1], [0, 0, 0, 1, 1]], [5, 5, 3, 2]),
    19: ([[1, 1, 1, 1, 1], [0, 1, 2, 1, 0], [0, 0, 1, 2, 1], [0, 0, 0, 1, 1]], [5, 4, 3, 2]),
    20: ([[1, 1, 1, 1], [2, 2, 2, 2], [1, -1, 1, -1], [3, 1, 2, 1]], [6, 12, 0, 10]),
    21: ([[1, 2, 1, 0, 1], [2, 4, 0, 1, 2], [1, 2, 1, 1, 1], [3, 6, 2, 1, 4]], [3, 6, 4, 9]),
    22: ([[1, 0, 2, 1, 3], [0, 1, 1, 2, 1], [2, 0, 4, 2, 6], [1, 1, 3, 3, 4]], [4, 3, 8, 7]),
    23: ([[1, 2, 3, 0, 1], [2, 4, 6, 0, 2], [1, 2, 3, 0, 1]], [4, 8, 5]),
    24: ([[1, 2, 0, 1, 1], [0, 1, 1, 0, 0], [0, 0, 1, 1, -1], [0, 0, 0, 1, 2], [0, 0, 0, 0, 1]], [4, 2, 3, 5, 1]),
    25: ([[1, 2, 1, 0, 3], [2, 4, 2, 0, 6], [1, 0, -1, 1, 0], [0, 1, 1, 1, 0], [2, 2, 1, 1, 3]], [6, 12, 0, 3, 5]),
    26: ([[1, 2, 1, -1], [2, 4, 3, 1], [1, 2, 2, 2]], [5, 14, 9]),
}
for n, (A, b) in PARAMETRICOS.items():
    _ej(n, "sistemas", [sistema(A, b)], GJ, f"""
Llevar la matriz aumentada a la forma escalonada reducida y responder:
a) variables básicas y libres; b) columnas pivote; c) consistente o inconsistente; d) solución general.

Sistema:
{ecuaciones(A, b)}

Matriz aumentada [A | b]:
{matriz_texto(A, b)}

Copia de la calculadora: la forma reducida (encierra los pivotes), qué variables son libres y la solución
paramétrica. Si aparece una fila [0 … 0 | c] con c ≠ 0, el sistema es INCONSISTENTE.
""")

A27, b27 = [[1, -2, -1, 3], [-2, 4, 5, -5], [3, -6, -6, 8]], [0, 3, 2]
_ej(27, "sistemas", [sistema(A27, b27)], GJ, f"""
¿Es consistente? Si lo es, solución general; si no, justificar con la forma escalonada reducida.

Sistema:
{ecuaciones(A27, b27)}

Matriz aumentada:
{matriz_texto(A27, b27)}

Copia la forma reducida: una fila [0 0 0 0 | c] con c ≠ 0 significa INCONSISTENTE; si no, escribe la
solución general con las variables libres.
""")

for n, A, b in [
    (28, [[3, 2, -1], [-1, 0, 4], [0, 2, 3]], [5, 2, -1]),
    (29, [[1, -1, 0], [2, 1, 1], [0, 1, -1]], [1, 2, 0]),
    (30, [[1, 1, 0], [2, -1, 1], [0, 1, 2]], [3, 4, 3]),
]:
    _ej(n, "sistemas", [sistema(A, b)], GJ + " (Opcional: así además compruebas la solución.)", f"""
Escribir el sistema en forma matricial Ax = b.

Sistema:
{ecuaciones(A, b)}

Matriz de coeficientes A (si falta una variable, su coeficiente es 0):
{matriz_texto(A)}

Vector incógnita x = (x₁, x₂, x₃)ᵀ          Vector de términos independientes b = {vector_texto(b)}ᵀ

Forma matricial:   A · x = b
""")

for n, A, v in [
    (31, [[1, 2, 0], [-1, 3, 2], [2, 0, -1]], [2, -1, 3]),
    (32, [["1/2", 0, "1/3"], [0, "1/2", "1/3"], ["1/3", "1/3", 0]], [1, 1, 1]),
    (33, [[2, 1, -1], [1, 1, 0], [0, 1, 1]], [1, 2, 1]),
]:
    columnas = _columnas(A)
    combinacion_txt = " + ".join(f"({formatear_valor(Fraction(c))})·{vector_texto(col)}" for c, col in zip(v, columnas))
    _ej(n, "matrices", [matrices(A, [[c] for c in v], operacion="producto", etiqueta="Cargar A y v (en B)")],
        "Pulsa «4. Producto» (A · B, donde B es el vector v).", f"""
Calcular Av y escribirlo como combinación lineal de las columnas de A.

A =
{matriz_texto(A)}
v = {vector_texto(v)}ᵀ   (en la calculadora va como matriz B de 3 × 1)

b) Sí: Av SIEMPRE es combinación lineal de las columnas de A, con los componentes de v como escalares.
c) Av = v₁·a₁ + v₂·a₂ + v₃·a₃ = {combinacion_txt}
   (el resultado numérico es el que da la calculadora en A · B)
""")

_ej(34, "operaciones_vectores", [
    vectores_op([-1, 2], [-3, -1], "sumar", "a) u + v"),
    vectores_op([-1, 2], [-6, -2], "restar", "a) u − 2v  (carga u y 2v)"),
    vectores_op([3, 2], [2, -1], "sumar", "b) u + v"),
    vectores_op([3, 2], [4, -2], "restar", "b) u − 2v  (carga u y 2v)"),
], "Para «u + v» pulsa «v₁ + v₂»; para «u − 2v» pulsa «v₁ − v₂» (ya se cargó 2v como v₂).", """
a) u = (−1, 2), v = (−3, −1)        b) u = (3, 2), v = (2, −1)

u − 2v se hace en dos pasos: primero 2v (multiplica cada componente por 2), luego u − 2v.
a) 2v = (−6, −2)        b) 2v = (4, −2)

Copia cada resultado de la calculadora: u + v y u − 2v para a) y b).
""")

_ej(35, "operaciones_vectores", [combinacion([[3, -2, 8], [5, 0, -9]], [2, -3, 8])],
    "Pulsa «¿b es combinación lineal?».", """
Ecuación vectorial:  x₁(3, −2, 8) + x₂(5, 0, −9) = (2, −3, 8)

Sistema equivalente:
   3x₁ + 5x₂ = 2
  −2x₁       = −3
   8x₁ − 9x₂ = 8

Matriz aumentada:
   [  3   5 │  2 ]
   [ −2   0 │ −3 ]
   [  8  −9 │  8 ]
Conclusión: si la calculadora dice que b SÍ es combinación lineal, el sistema tiene solución (copia x₁, x₂);
si no, el sistema es inconsistente.
""")

_ej(36, "vectores", [independencia([[3, -2], [7, 3], [-2, 1]])], "Pulsa «Analizar».", """
Ecuación vectorial homogénea:  x₁(3, −2) + x₂(7, 3) + x₃(−2, 1) = (0, 0)

Sistema equivalente:
   3x₁ + 7x₂ − 2x₃ = 0
  −2x₁ + 3x₂ +  x₃ = 0

Son 3 vectores en ℝ² (más vectores que componentes) → hay una variable libre → SÍ existe una solución
distinta de la trivial (los vectores son linealmente dependientes). Copia la relación no trivial que da la calculadora.
""")

A37 = [[0, 1, 5], [4, 6, -1], [-1, 3, -8]]
_ej(37, "sistemas", [sistema(A37, [0, 0, 0])], GJ, f"""
Ecuación vectorial equivalente:
   x₁(0, 4, −1) + x₂(1, 6, 3) + x₃(5, −1, −8) = (0, 0, 0)

Sistema (homogéneo):
{ecuaciones(A37, [0, 0, 0])}

Si la forma reducida tiene 3 pivotes, la única solución es la trivial (0, 0, 0); si tiene una variable libre,
hay infinitas soluciones.
""")

A38, b38 = [[3, -2, 4], [-2, -7, 5], [5, 4, -3]], [3, 1, 2]
_ej(38, "sistemas", [sistema(A38, b38)], GJ, f"""
Ecuación vectorial equivalente:
   x₁(3, −2, 5) + x₂(−2, −7, 4) + x₃(4, 5, −3) = (3, 1, 2)

Sistema:
{ecuaciones(A38, b38)}

Copia la forma reducida y la conclusión (solución única, infinitas o ninguna).
""")

for n, A, b in [
    (39, [[1, -4, 2], [0, 3, 5], [-2, 8, -4]], [3, -7, -3]),
    (40, [[1, 0, 5], [-2, 1, -6], [0, 2, 8]], [2, -1, 6]),
]:
    columnas = _columnas(A)
    _ej(n, "operaciones_vectores", [combinacion(columnas, b, "Cargar columnas de A y b")],
        "Pulsa «¿b es combinación lineal?».", f"""
¿b es combinación lineal de las columnas de A?  ⇔  ¿el sistema [a₁ a₂ a₃ | b] es consistente?

Columnas: a₁ = {vector_texto(columnas[0])}, a₂ = {vector_texto(columnas[1])}, a₃ = {vector_texto(columnas[2])}
b = {vector_texto(b)}

Matriz aumentada:
{matriz_texto(A, b)}

Conclusión: SÍ si hay solución (copia los escalares); NO si aparece una fila [0 0 0 | c ≠ 0].
""")

for n, vs, b in [
    (41, [[1, -2, 0], [0, 1, 2], [5, -6, 8]], [2, -1, 6]),
    (42, [[1, 0, 1], [-2, 3, -2], [-6, 7, 5]], [11, -5, 9]),
]:
    A = [[vs[j][i] for j in range(3)] for i in range(3)]
    _ej(n, "operaciones_vectores", [combinacion(vs, b)], "Pulsa «¿b es combinación lineal?».", f"""
¿b es combinación lineal de a₁, a₂, a₃?  ⇔  ¿x₁a₁ + x₂a₂ + x₃a₃ = b tiene solución?

a₁ = {vector_texto(vs[0])}, a₂ = {vector_texto(vs[1])}, a₃ = {vector_texto(vs[2])}, b = {vector_texto(b)}

Matriz aumentada [a₁ a₂ a₃ | b]:
{matriz_texto(A, b)}

Copia los escalares x₁, x₂, x₃ si existe la combinación.
""")

_ej(43, "operaciones_vectores", [combinacion([[1, -1, -2], [5, -4, -7], [-3, 1, 0]], [-4, 3, 5],
                                             "Comprobar con h = 5")],
    "Pulsa «¿b es combinación lineal?» para COMPROBAR que con h = 5 sí funciona.", """
La calculadora no trabaja con letras: la h se resuelve en el papel y luego se comprueba con h = 5.

Matriz aumentada [v₁ v₂ v₃ | y]:
   [  1   5  −3 │ −4 ]
   [ −1  −4   1 │  3 ]
   [ −2  −7   0 │  h ]

F₂ → F₂ + F₁:   [ 0  1  −2 │ −1 ]
F₃ → F₃ + 2F₁:  [ 0  3  −6 │ h − 8 ]
F₃ → F₃ − 3F₂:  [ 0  0   0 │ h − 8 + 3 ] = [ 0 0 0 │ h − 5 ]

Para que el sistema sea consistente la última fila debe ser 0 = 0:  h − 5 = 0  →  h = 5.
Respuesta: y está en Gen{v₁, v₂, v₃} solo si h = 5.
""")

U, V, W, Z = [3, 2, -4], [-6, 1, 7], [0, -5, 2], [3, 7, -5]
_PAPEL_PARES = """
Dos vectores son linealmente DEPENDIENTES solo si uno es múltiplo del otro; si no, son INDEPENDIENTES.
u = (3, 2, −4), v = (−6, 1, 7), w = (0, −5, 2), z = (3, 7, −5)
Para cada par, copia el veredicto de la calculadora (L.I. o L.D.) y su justificación (pivotes).
"""
_ej(44, "vectores", [independencia([U, V], "a) {u, v}"), independencia([U, W], "b) {u, w}"),
                     independencia([U, Z], "c) {u, z}")], "Pulsa «Analizar» después de cargar cada inciso.",
    _PAPEL_PARES)
_ej(45, "vectores", [independencia([V, W], "d) {v, w}"), independencia([V, Z], "e) {v, z}"),
                     independencia([W, Z], "f) {w, z}")], "Pulsa «Analizar» después de cargar cada inciso.",
    _PAPEL_PARES)

_ej(46, "vectores", [independencia([[0, 1, -2], [0, -4, 1], [0, -7, 8]])], "Pulsa «Analizar».", """
Cada polinomio se escribe como vector de coeficientes (término independiente, x, x²):
   p₁ = x − 2x²    →  (0,  1, −2)
   p₂ = x² − 4x    →  (0, −4,  1)
   p₃ = −7x + 8x²  →  (0, −7,  8)

c₁p₁ + c₂p₂ + c₃p₃ = 0 lleva al sistema homogéneo con esos vectores como columnas.
Como los tres viven en el plano de {x, x²} (dimensión 2), son 3 vectores en un espacio de dimensión 2
→ son linealmente DEPENDIENTES. Copia la relación no trivial que da la calculadora.
""")

_ej(47, "vectores", [independencia([[1, 2, 0], [0, 3, 1]])], "Pulsa «Analizar».", """
v₁ = (1, 2, 0), v₂ = (0, 3, 1). Dos vectores: son dependientes solo si uno es múltiplo del otro.
Plantea c₁v₁ + c₂v₂ = 0 y copia el veredicto (pivotes en cada columna → L.I.).
""")
_ej(48, "vectores", [independencia([[1, -1, 0], [1, 1, 2], [1, 0, 1]])], "Pulsa «Analizar».", """
Vectores: (1, −1, 0), (1, 1, 2), (1, 0, 1). Plantea c₁v₁ + c₂v₂ + c₃v₃ = 0 con los vectores como columnas.
3 pivotes → L.I.;  menos de 3 → L.D. (copia la relación no trivial).
""")

A49, b49 = [[1, 4, -5], [2, -1, 8]], [0, 9]
_ej(49, "sistemas", [sistema(A49, b49)], GJ, f"""
Intersección de los dos planos = soluciones del sistema:
{ecuaciones(A49, b49)}

Matriz aumentada:
{matriz_texto(A49, b49)}

Hay 3 incógnitas y 2 ecuaciones: si es consistente queda una variable libre (x₃ = t) y la intersección
es una RECTA. Copia la solución paramétrica (x₁, x₂, x₃) en función de t.
""")

# ---------------------------------------------------------------- problemas (50–60)
PROBLEMA = "Problema"

_ej(50, "sistemas", [sistema([[30, 40], [600, 380]], [240, 2824])], GJ, """
Variables:  x₁ = días que opera la mina 1,   x₂ = días que opera la mina 2.

a) 5v₁ = 5(30, 600) = (150, 3000): lo que produce la mina 1 en 5 días: 150 t de cobre y 3000 kg de plata.

b) Ecuación vectorial:  x₁(30, 600) + x₂(40, 380) = (240, 2824)

c) Sistema:
   30x₁ +  40x₂ =  240     (toneladas de cobre)
  600x₁ + 380x₂ = 2824     (kg de plata)

Matriz aumentada:
   [  30   40 │  240 ]
   [ 600  380 │ 2824 ]
Sistema NO homogéneo; los vectores v₁ y v₂ son independientes (no son múltiplos).
""", PROBLEMA)

_ej(51, "sistemas", [sistema([[2, 0, -1, 0], [3, 0, 0, -2], [0, 1, 0, -1]], [0, 0, 0])], GJ, """
Variables (coeficientes):  x₁ Al₂O₃ + x₂ C → x₃ Al + x₄ CO₂
Vectores (Al, O, C):  Al₂O₃ = (2, 3, 0),  C = (0, 0, 1),  Al = (1, 0, 0),  CO₂ = (0, 2, 1)

Ecuación vectorial:  x₁(2, 3, 0) + x₂(0, 0, 1) = x₃(1, 0, 0) + x₄(0, 2, 1)

Sistema (todo a la izquierda, HOMOGÉNEO):
   Al:  2x₁       − x₃        = 0
   O:   3x₁             − 2x₄ = 0
   C:         x₂        −  x₄ = 0

Matriz aumentada:
   [ 2  0  −1   0 │ 0 ]
   [ 3  0   0  −2 │ 0 ]
   [ 0  1   0  −1 │ 0 ]
La calculadora deja x₄ libre: x₁ = (2/3)x₄, x₂ = x₄, x₃ = (4/3)x₄. Con x₄ = 3 (para que todo sea entero):
x₁ = 2, x₂ = 3, x₃ = 4, x₄ = 3   →   2Al₂O₃ + 3C → 4Al + 3CO₂
""", PROBLEMA)

_ej(52, "sistemas", [sistema([[1, 0, -3, 0, 0], [1, 8, -5, -2, 0], [1, 6, -6, 0, -1], [3, 7, -7, -1, -2]],
                             [0, 0, 0, 0])], GJ, """
x₁ NaHCO₃ + x₂ H₃C₆H₅O₇ → x₃ Na₃C₆H₅O₇ + x₄ H₂O + x₅ CO₂
Vectores (Na, H, C, O):
   NaHCO₃ = (1, 1, 1, 3),  H₃C₆H₅O₇ = (0, 8, 6, 7),  Na₃C₆H₅O₇ = (3, 5, 6, 7),  H₂O = (0, 2, 0, 1),  CO₂ = (0, 0, 1, 2)

Sistema HOMOGÉNEO (átomos de la izquierda − derecha = 0):
   Na:  x₁              − 3x₃                = 0
   H:   x₁ + 8x₂        − 5x₃ − 2x₄          = 0
   C:   x₁ + 6x₂        − 6x₃        −  x₅   = 0
   O:  3x₁ + 7x₂        − 7x₃ −  x₄  − 2x₅   = 0

La calculadora deja x₅ libre; con x₅ = 3 (enteros mínimos):
x₁ = 3, x₂ = 1, x₃ = 1, x₄ = 3, x₅ = 3  →  3NaHCO₃ + H₃C₆H₅O₇ → Na₃C₆H₅O₇ + 3H₂O + 3CO₂
""", PROBLEMA)

_ej(53, "sistemas", [sistema([[3, 0, -2, 0, 0], [1, 3, -1, 0, -2], [0, 1, 0, -1, 0], [0, 1, 0, 0, -1]],
                             [0, 0, 0, 0])], GJ, """
a) Variables: x₁ H₃O⁺ + x₂ CaCO₃ → x₃ H₂O + x₄ Ca²⁺ + x₅ CO₂

b) Vectores (H, O, Ca, C):
   H₃O⁺ = (3, 1, 0, 0),  CaCO₃ = (0, 3, 1, 1),  H₂O = (2, 1, 0, 0),  Ca²⁺ = (0, 0, 1, 0),  CO₂ = (0, 2, 0, 1)

c) Sistema HOMOGÉNEO:
   H:   3x₁       − 2x₃               = 0
   O:    x₁ + 3x₂ −  x₃        − 2x₅  = 0
   Ca:        x₂        −  x₄          = 0
   C:         x₂               −  x₅  = 0

d) La calculadora deja una variable libre; con enteros mínimos:
   x₁ = 2, x₂ = 1, x₃ = 3, x₄ = 1, x₅ = 1   →   2H₃O⁺ + CaCO₃ → 3H₂O + Ca²⁺ + CO₂
   Átomos: H 6 = 6, O 2+3 = 3+2, Ca 1 = 1, C 1 = 1.   Carga: izquierda 2(+1) = +2, derecha (+2) ✓
""", PROBLEMA)

_ej(54, "sistemas", [sistema([[2, 0, -1, 0], [3, 0, 0, -1], [0, 2, -3, -2], [0, 1, -3, 0]], [0, 0, 0, 0])], GJ, """
x₁ B₂S₃ + x₂ H₂O → x₃ H₃BO₃ + x₄ H₂S
Vectores (B, S, H, O):  B₂S₃ = (2, 3, 0, 0),  H₂O = (0, 0, 2, 1),  H₃BO₃ = (1, 0, 3, 3),  H₂S = (0, 1, 2, 0)

Sistema HOMOGÉNEO:
   B:  2x₁        −  x₃        = 0
   S:  3x₁               −  x₄ = 0
   H:        2x₂  − 3x₃  − 2x₄ = 0
   O:         x₂  − 3x₃        = 0

Con la variable libre elegida para obtener enteros mínimos:
x₁ = 1, x₂ = 6, x₃ = 2, x₄ = 3   →   B₂S₃ + 6H₂O → 2H₃BO₃ + 3H₂S
""", PROBLEMA)

_ej(55, "sistemas", [sistema([[1, 0, -6, 0], [0, 2, -12, 0], [2, 1, -6, -2]], [0, 0, 0])], GJ, """
x₁ CO₂ + x₂ H₂O → x₃ C₆H₁₂O₆ + x₄ O₂
Vectores (C, H, O):  CO₂ = (1, 0, 2),  H₂O = (0, 2, 1),  C₆H₁₂O₆ = (6, 12, 6),  O₂ = (0, 0, 2)

Sistema HOMOGÉNEO:
   C:   x₁        − 6x₃        = 0
   H:        2x₂ − 12x₃        = 0
   O:  2x₁ + x₂  −  6x₃ − 2x₄  = 0

Enteros sin divisor común: x₁ = 6, x₂ = 6, x₃ = 1, x₄ = 6   →   6CO₂ + 6H₂O → C₆H₁₂O₆ + 6O₂
""", PROBLEMA)

_ej(56, "sistemas", [sistema([[1, -1, 0, 0, 0, 0], [0, 1, -1, 1, -1, 0], [0, 0, 0, 0, 1, -1],
                              [0, 0, 0, 1, 0, -1], [1, 0, -1, 0, 0, 0]], [-50, 0, 60, 50, -40])], GJ, """
Regla de cada nodo: lo que ENTRA = lo que SALE.
   A:  30 + x₂ = 80 + x₁        →   x₁ − x₂           = −50
   B:  x₃ + x₅ = x₂ + x₄        →   x₂ − x₃ + x₄ − x₅ =   0
   C:  100 + x₆ = 40 + x₅       →   x₅ − x₆           =  60
   D:  x₄ + 40 = 90 + x₆        →   x₄ − x₆           =  50
   E:  60 + x₁ = 20 + x₃        →   x₁ − x₃           = −40
Matriz aumentada (x₁ … x₆):
   [ 1 −1  0  0  0  0 │ −50 ]
   [ 0  1 −1  1 −1  0 │   0 ]
   [ 0  0  0  0  1 −1 │  60 ]
   [ 0  0  0  1  0 −1 │  50 ]
   [ 1  0 −1  0  0  0 │ −40 ]
a) Patrón general (x₃ y x₆ libres):  x₁ = x₃ − 40,  x₂ = x₃ + 10,  x₄ = x₆ + 50,  x₅ = x₆ + 60.
b) Flujos no negativos: x₁ ≥ 0 obliga a x₃ ≥ 40, y x₆ ≥ 0. Mínimos (x₃ = 40, x₆ = 0):
   x₂ = 50,  x₃ = 40,  x₄ = 50,  x₅ = 60.
""", PROBLEMA)

_ej(57, "sistemas", [sistema([[110, 130], [4, 3], [20, 18], [2, 5]], [295, 9, 48, 8])], GJ, """
Variables: x₁ = porciones de Cheerios,  x₂ = porciones de Quaker 100% Natural.
Vectores por porción (calorías, proteínas, carbohidratos, grasa):
   Cheerios = (110, 4, 20, 2),   Quaker = (130, 3, 18, 5),   meta = (295, 9, 48, 8)

a) Ecuación vectorial:  x₁(110, 4, 20, 2) + x₂(130, 3, 18, 5) = (295, 9, 48, 8)

b) Ecuación matricial  Ax = b:
   [ 110  130 ]          [ 295 ]
   [   4    3 ] [x₁]  =  [   9 ]
   [  20   18 ] [x₂]     [  48 ]
   [   2    5 ]          [   8 ]
Si la calculadora da solución, la mezcla SÍ es posible (x₁ = 1.5 porciones de Cheerios y x₂ = 1 de Quaker).
""", PROBLEMA)

_ej(58, "sistemas", [sistema([["9/10", "-1/10", "-1/5"], ["-4/5", "9/10", "-2/5"], ["-1/10", "-4/5", "3/5"]],
                             [0, 0, 0])], GJ, """
a) Tabla de intercambio (cada COLUMNA es cómo reparte su producción un sector):
                       Combustibles   Manufactura   Servicios      Compra
   Combustibles            0.1           0.1           0.2         ← p_C
   Manufactura             0.8           0.1           0.4         ← p_M
   Servicios               0.1           0.8           0.4         ← p_S

b) Ingresos = gastos de cada sector:
   p_C = 0.1p_C + 0.1p_M + 0.2p_S   →   0.9p_C − 0.1p_M − 0.2p_S = 0
   p_M = 0.8p_C + 0.1p_M + 0.4p_S   →  −0.8p_C + 0.9p_M − 0.4p_S = 0
   p_S = 0.1p_C + 0.8p_M + 0.4p_S   →  −0.1p_C − 0.8p_M + 0.6p_S = 0
   Matriz aumentada (en fracciones):
   [  9/10  −1/10  −1/5 │ 0 ]
   [ −4/5    9/10  −2/5 │ 0 ]
   [ −1/10  −4/5    3/5 │ 0 ]

c) La calculadora deja p_S libre:  p_C = (22/73)p_S,  p_M = (52/73)p_S.  Con p_S = 100:
   p_C = 2200/73 ≈ 30.14,   p_M = 5200/73 ≈ 71.23,   p_S = 100.
""", PROBLEMA)

_ej(59, "sistemas", [sistema([[2, 3, 5], [10, 8, 16], [3, 4, 6]], [180, 600, 240])], GJ, """
Variables:  x₁ = sillas,  x₂ = mesas,  x₃ = escritorios (por semana).
   Madera:    2x₁ + 3x₂ +  5x₃ = 180
   Tornillos: 10x₁ + 8x₂ + 16x₃ = 600
   Horas:     3x₁ + 4x₂ +  6x₃ = 240
Matriz aumentada:
   [  2  3   5 │ 180 ]
   [ 10  8  16 │ 600 ]
   [  3  4   6 │ 240 ]
Sistema NO homogéneo. Copia la solución que da la calculadora (cantidades de cada mueble).
""", PROBLEMA)

_ej(60, "sistemas", [sistema([[1, 1, 1], [4, 6, 8], [-2, 0, 1]], [12000, 78000, 0])], GJ, """
Variables:  x₁ = dinero al 4 %,  x₂ = dinero al 6 %,  x₃ = dinero al 8 %.
   Total invertido:   x₁ + x₂ + x₃ = 12 000
   Intereses:         0.04x₁ + 0.06x₂ + 0.08x₃ = 780   (× 100 →  4x₁ + 6x₂ + 8x₃ = 78 000)
   Condición:         x₃ = 2x₁   →   −2x₁ + x₃ = 0
Matriz aumentada:
   [  1  1  1 │ 12000 ]
   [  4  6  8 │ 78000 ]
   [ −2  0  1 │     0 ]
Copia la solución: cuánto se invirtió en cada fondo.
""", PROBLEMA)

# ================================================================ UNIDAD II (61–100)
for n, A, u, v in [
    (61, [[3, -2], [4, 1]], [2, -1], [1, 3]),
    (62, [["1/2", "1/3"], ["-1/3", "1/2"]], [1, 0], [0, 1]),
    (63, [[2, -1], [1, 3]], [1, 2], [3, -1]),
]:
    _ej(n, "propiedades", [linealidad(A, u, v)], "Pulsa «Verificar linealidad».", f"""
Verificar A(u + v) = Au + Av.
A =
{matriz_texto(A)}
u = {vector_texto(u)}ᵀ,  v = {vector_texto(v)}ᵀ

1) u + v y luego A(u + v)    2) Au y Av por separado    3) Au + Av
4) Conclusión: si los dos lados dan el mismo vector, se cumple la propiedad distributiva.
Copia los vectores que muestra la calculadora en cada paso.
""")

A64, B64, C64 = _F([[3, -1], [0, -3], [5, 1]]), _F([[12, -6], [-9, 0], [0, 6]]), _F([[-3, -1, -5], [-2, 0, 1]])
B64k = multiplicar_escalar_matriz(Fraction(5, 3), B64)
D64 = resta_matrices(A64, B64k)
_ej(64, "matrices", [
    matrices(_texto_fracciones(B64), k="5/3", operacion="escalar", etiqueta="Paso 1: (5/3)·B  (B va en la casilla A)"),
    matrices(_texto_fracciones(A64), _texto_fracciones(B64k), operacion="resta", etiqueta="Paso 2: A − (5/3)B"),
    matrices(_texto_fracciones(D64), _texto_fracciones(C64), operacion="producto", etiqueta="Paso 3: (A − (5/3)B)·C"),
], "Paso 1: «3. Escalar».  Paso 2: «2. Resta».  Paso 3: «4. Producto».", f"""
Operación:  (A − (5/3)B) · C
A =
{matriz_texto(A64)}
B =
{matriz_texto(B64)}
C =
{matriz_texto(C64)}
Paso 1: (5/3)B =
{matriz_texto(B64k)}
Paso 2: A − (5/3)B =
{matriz_texto(D64)}
Paso 3: (A − (5/3)B)·C  (3×2 por 2×3 → resultado 3×3): cópialo de la calculadora.
""")

C65, A65, B65 = _F([[-1, 8, -3], [0, 10, -4]]), _F([[5, -6], [-1, 0], [0, 3]]), _F([[-2, 4], [0, 2], [-4, -6]])
B65k = multiplicar_escalar_matriz(Fraction(1, 2), B65)
D65 = resta_matrices(A65, B65k)
_ej(65, "matrices", [
    matrices(_texto_fracciones(B65), k="1/2", operacion="escalar", etiqueta="Paso 1: (1/2)·B  (B va en la casilla A)"),
    matrices(_texto_fracciones(A65), _texto_fracciones(B65k), operacion="resta", etiqueta="Paso 2: A − (1/2)B"),
    matrices(_texto_fracciones(C65), _texto_fracciones(D65), operacion="producto", etiqueta="Paso 3: C·(A − (1/2)B)"),
], "Paso 1: «3. Escalar».  Paso 2: «2. Resta».  Paso 3: «4. Producto».", f"""
Operación:  C · (A − (1/2)B),  con C la matriz 2×3 de la izquierda.
C =
{matriz_texto(C65)}
A =
{matriz_texto(A65)}
B =
{matriz_texto(B65)}
Paso 1: (1/2)B =
{matriz_texto(B65k)}
Paso 2: A − (1/2)B =
{matriz_texto(D65)}
Paso 3: C·(A − (1/2)B)  (2×3 por 3×2 → resultado 2×2): cópialo de la calculadora.
""")

TEOREMA_RT = "(r(A + B))ᵀ = r(Aᵀ + Bᵀ)"
for n, A, B, r in [
    (66, [[2, -1], [0, 3], [-4, 5]], [[-1, 4], [2, -2], [1, 0]], -2),
    (67, [[1, -2], [3, 4], [-1, 2]], [[2, 1], [-3, 0], [5, -4]], 3),
]:
    _ej(n, "propiedades", [transposicion(TEOREMA_RT, A, B, r)], "Pulsa «Verificar transposición».", f"""
Verificar (r(A + B))ᵀ = r(Aᵀ + Bᵀ) con r = {r}.
A =
{matriz_texto(A)}
B =
{matriz_texto(B)}
Lado izquierdo: A + B → r(A + B) → transpuesta.   Lado derecho: Aᵀ, Bᵀ → Aᵀ + Bᵀ → r(Aᵀ + Bᵀ).
Si las dos matrices finales (3 → 2×3) coinciden, se cumple. Copia cada paso de la calculadora.
""")

A68, B68 = _F([[-1, 0, 2], [1, 3, -2], [0, 2, -3]]), _F([[-2, 0, -3], [2, -2, -1], [3, 1, 0]])
AB68, AT68, BT68 = multiplicar_matrices(A68, B68), transponer_matriz(A68), transponer_matriz(B68)
_ej(68, "matrices", [
    matrices(_texto_fracciones(A68), _texto_fracciones(B68), operacion="producto", etiqueta="Paso 1: A·B"),
    matrices(_texto_fracciones(A68), operacion="transpuesta", etiqueta="Paso 2: Aᵀ"),
    matrices(_texto_fracciones(AT68), _texto_fracciones(AB68), operacion="resta", etiqueta="a) Aᵀ − AB"),
    matrices(_texto_fracciones(B68), operacion="transpuesta", etiqueta="Paso 3: Bᵀ  (B va en la casilla A)"),
    matrices(_texto_fracciones(AB68), _texto_fracciones(BT68), operacion="resta", etiqueta="b) AB − Bᵀ"),
], "A·B: «4. Producto».  Aᵀ y Bᵀ: «5. Transpuesta».  Las restas: «2. Resta».", f"""
A =
{matriz_texto(A68)}
B =
{matriz_texto(B68)}
A·B =
{matriz_texto(AB68)}
Aᵀ =
{matriz_texto(AT68)}
Bᵀ =
{matriz_texto(BT68)}
a) Aᵀ − AB  y  b) AB − Bᵀ: copia los resultados de la calculadora.
""")

for n, A in [
    (69, [[3, 4, 1], [1, 1, 2], [2, 2, 1]]),
    (70, [[1, 0, 0, 3], [0, -1, 0, 4], [2, 3, 0, 0], [1, 5, -2, 6]]),
    (71, [[1, 0, -1, 0], [2, 1, 0, -3], [0, -2, 1, 1], [1, 2, 0, -1]]),
    (72, [[1, 0, 1, 1], [0, 2, 0, 0], [0, 1, -2, 0], [-1, 0, -2, 1]]),
    (73, [[1, 3, 5, 2], [0, -1, 3, 4], [2, 1, 9, 6], [3, 2, 4, 8]]),
    (74, [[1, -3, 1, -2], [2, -5, -1, -2], [0, -4, 5, 1], [-3, 10, -6, 8]]),
]:
    consejo = ("Tip: la columna 3 tiene un solo número distinto de 0: expande por esa columna (cofactores)."
               if n == 70 else "Usa reducción por filas (y cofactores en la columna con más ceros).")
    _ej(n, "determinantes", [determinante(A)], "Pulsa «Calcular determinante».", f"""
Calcular det de la matriz:
{matriz_texto(A)}
{consejo}
Copia las operaciones de fila (cada intercambio cambia el signo) y el valor final de det.
""")

_ej(75, "determinantes", [determinante([[5, -3, 2], [-7, 3, -7], [9, -5, 5]])], "Pulsa «Calcular determinante».", """
Se forma la matriz con v₁, v₂, v₃ como COLUMNAS:
   [  5  −3   2 ]
   [ −7   3  −7 ]
   [  9  −5   5 ]
Si det ≠ 0 → linealmente INDEPENDIENTES;  si det = 0 → DEPENDIENTES.
""")

_ej(76, "propiedades", [inv_det("det(AB) = det(A)det(B)", [[2, 1, 0], [1, 3, 1], [0, 1, 2]],
                                 [[1, 0, 2], [0, 1, 1], [1, 1, 0]])],
    "Pulsa «Verificar inversa/determinante» (el teorema det(AB) = det(A)det(B) ya está elegido).", """
A =
   [ 2  1  0 ]
   [ 1  3  1 ]
   [ 0  1  2 ]
B =
   [ 1  0  2 ]
   [ 0  1  1 ]
   [ 1  1  0 ]
Calcula det(A), det(B), AB y det(AB); verifica que det(AB) = det(A)·det(B). Copia los valores de la calculadora.
""")

_ej(77, "matrices", [matrices([[1, -2, -1], [-1, 5, 6], [5, -4, 5]], operacion="inversa")],
    "Pulsa «6. Determinante» para justificar y luego «7. Inversa G-J».", """
A =
   [  1  −2  −1 ]
   [ −1   5   6 ]
   [  5  −4   5 ]
Primero det(A): si det(A) = 0, A NO tiene inversa (no hay que calcularla); si det(A) ≠ 0, sí la tiene.
Copia el determinante y, si existe, la inversa y la comprobación A·A⁻¹ = I.
""")
_ej(78, "matrices", [matrices([[2, 3, 4], [2, 3, 4], [2, 3, 4]], operacion="determinante")],
    "Pulsa «6. Determinante».", """
A =
   [ 2  3  4 ]
   [ 2  3  4 ]
   [ 2  3  4 ]
Las tres filas son iguales → al restar filas quedan filas de ceros → det(A) = 0 → A NO es invertible.
(También: tiene un solo pivote, no 3.)
""")
_ej(79, "matrices", [matrices([[2, 1, 1], [1, 3, 2], [1, 0, 0]], operacion="inversa")],
    "Pulsa «7. Inversa G-J».", """
Formar [A | I] y reducir con Gauss-Jordan hasta [I | A⁻¹]:
   [ 2  1  1 │ 1  0  0 ]
   [ 1  3  2 │ 0  1  0 ]
   [ 1  0  0 │ 0  0  1 ]
Copia los pasos principales, la inversa y la verificación A·A⁻¹ = I.
""")

for n, A in [
    (80, [["1/2", "1/2", 0], [0, "1/2", "1/2"], ["1/2", 0, 1]]),
    (81, [[2, 1, 0], [1, 1, 1], [0, 2, 1]]),
    (82, [[1, 2, 0], [0, 1, 1], [1, 0, 1]]),
    (83, [[1, 1, 1], [3, 0, -4], [1, 2, 5]]),
    (84, [[2, 1, -1], [1, 2, 3], [-1, 1, 2]]),
    (85, [[1, 2, 3], [2, 3, 4], [3, 1, 2]]),
]:
    _ej(n, "matrices", [matrices(A, operacion="adjunta")], "Pulsa «8. Inversa adjunta».", f"""
Inversa por la matriz adjunta:
A =
{matriz_texto(A)}
1) det(A)   2) ¿tiene inversa? (det ≠ 0)   3) menores y cofactores Cᵢⱼ = (−1)ⁱ⁺ʲ·Mᵢⱼ
4) matriz de cofactores y su transpuesta = adj(A)   5) A⁻¹ = (1/det A)·adj(A)   6) verificar A·A⁻¹ = I
Copia cada uno de esos resultados de la calculadora.
""")

for n, A in [
    (86, [[1, 0, 1, 2, 1], [2, 1, 0, 1, 1], [1, 2, 1, 0, 1], [0, 1, 2, 1, 2], [1, 0, 1, 1, 1]]),
    (87, [[1, 1, 2, 2, 1], [2, 0, 1, 0, 1], [1, 1, 0, 0, 1], [1, 1, 0, 1, 0], [2, 0, 1, 1, 1]]),
    (88, [[0, 1, 1, 1, 0], [1, 1, 0, 1, 0], [1, 1, 1, 1, 1], [1, 0, 1, 2, 1], [1, 0, 1, 0, 0]]),
    (89, [[1, 0, 0, 0, 0], [2, 1, 0, 0, 0], [1, 1, 1, 0, 0], [0, 1, 2, 1, 0], [1, 0, 1, 1, 3]]),
]:
    _ej(n, "matrices", [matrices(A, operacion="inversa")],
        "Pulsa «6. Determinante» y luego «7. Inversa G-J».", f"""
A (5 × 5) =
{matriz_texto(A)}
a) det(A): si es ≠ 0, A es invertible.
b) Gauss-Jordan sobre [A | I] hasta [I | A⁻¹]: copia la inversa.
c) Comprobación A·A⁻¹ = I (la calculadora la muestra al final).
""")

for n, A, b in [
    (90, [[3, -4], [-2, 3]], [15, -12]),
    (91, [[5, -3], [2, -7]], [-19, -25]),
    (92, [[2, -4], [4, 12]], [5, 15]),
    (93, [[2, 1, 1], [3, -2, -3], [8, 2, 5]], [6, 5, 11]),
    (94, [[2, 2, 1], [1, 2, 1], [-1, 1, 3]], [7, 0, 1]),
    (95, [[-5, 8, 10], [1, -7, 0], [10, 10, 6]], [-8, -2, 9]),
]:
    _ej(n, "sistemas", [sistema(A, b, metodo="Cramer")], "Pulsa «Resolver» (método Cramer ya seleccionado).", f"""
Regla de Cramer:  xᵢ = det(Aᵢ) / det(A), donde Aᵢ cambia la columna i de A por b.
Sistema:
{ecuaciones(A, b)}
A =
{matriz_texto(A)}
b = {vector_texto(b)}
Copia det(A), cada det(Aᵢ) y las soluciones (en fracción si no son enteras).
""")

for n, A, b in [
    (96, [[2, -6, 4], [-4, 8, 0], [0, -4, 6]], [2, -4, 6]),
    (97, [[3, -7, -2], [-3, 5, 1], [6, -4, 0]], [-7, 5, 2]),
    (98, [[1, -1, 2], [1, -3, 1], [3, 7, 5]], [0, -5, 7]),
    (99, [[2, -4, 2], [-4, 5, 2], [6, -9, 1]], [6, 0, 6]),
    (100, [[2, 1, 1], [4, 3, 3], [8, 7, 9]], [4, 10, 24]),
]:
    _ej(n, "lu", [lu(A, b)], "Pulsa «Factorizar y resolver» (sin pivoteo, A = LU).", f"""
Resolver Ax = b con A = LU: primero Ly = b (sustitución hacia adelante) y luego Ux = y (hacia atrás).
A =
{matriz_texto(A)}
b = {vector_texto(b)}
La calculadora obtiene L y U (deben coincidir con las de la guía) y comprueba L·U = A.
Copia L, U, el vector y y la solución x.
""")

# ================================================================ UNIDAD IV (101–131)
NOTACION = "Para binarios pulsa «Convertir a decimal»; para decimales, «Descomponer y convertir»."
_PAPEL_NOTACION = """
Base 2: cada dígito por su potencia de 2 (de derecha a izquierda: 2⁰, 2¹, 2², …) y se suma → número en base 10.
Base 10: cada cifra por su potencia de 10 (valor posicional).
Copia la descomposición y la suma que muestra la calculadora para cada inciso.
"""
_ej(101, "metodos_numericos", [binario("1101011", "a) 1101011₂"), binario("1011100", "b) 1011100₂")],
    NOTACION, _PAPEL_NOTACION)
_ej(102, "metodos_numericos", [binario("1110101", "c) 1110101₂"), binario("1001110", "d) 1001110₂")],
    NOTACION, _PAPEL_NOTACION)
_ej(103, "metodos_numericos", [binario("1111111", "e) 1111111₂"), decimal("57203", "f) 57 203₁₀")],
    NOTACION, _PAPEL_NOTACION)
_ej(104, "metodos_numericos", [decimal("34518", "g) 34 518₁₀"), decimal("92406", "h) 92 406₁₀")],
    NOTACION, _PAPEL_NOTACION)
_ej(105, "metodos_numericos", [decimal("61782", "i) 61 782₁₀"), decimal("20145", "j) 20 145₁₀")],
    NOTACION, _PAPEL_NOTACION)

_ej(106, "metodos_numericos", [propagacion("x**3", "2.5", "0.01")], "Pulsa «Calcular propagación».", """
f(x) = x³,  x = 2.5,  Δx = 0.01,  f'(x) = 3x²
a) Aproximación diferencial:  df = f'(x)·dx = 3(2.5)²(0.01) = 18.75 · 0.01 = 0.1875
b) Cambio exacto:  Δf = f(2.51) − f(2.5) = 15.813251 − 15.625 = 0.188251
c) Diferencia |Δf − df| = 0.000751  (≈ 0.4 % de Δf): la aproximación diferencial es muy cercana.
""")

_ej(107, "metodos_numericos", [errores("10000", "9999", "Puente (10 000 cm)"), errores("10", "9", "Remache (10 cm)")],
    "Pulsa «Calcular errores» con cada carga.", """
Error verdadero Eₜ = valor verdadero − aproximado;   εₜ = |Eₜ / valor verdadero| · 100 %
Puente:   Eₜ = 10 000 − 9 999 = 1 cm;   εₜ = 1/10 000 · 100 = 0.01 %
Remache:  Eₜ = 10 − 9 = 1 cm;           εₜ = 1/10 · 100 = 10 %
Los dos tienen el mismo error absoluto (1 cm), pero el del REMACHE es más grave: 10 % frente a 0.01 %.
""")

_ej(108, "metodos_numericos", [serie("0.5", "0.05", "1.648721")], "Pulsa «Calcular serie».", """
eˣ = 1 + x + x²/2! + x³/3! + …   con x = 0.5,  valor verdadero 1.648721,  εs = 0.05 %
En cada paso:  εt = |(verdadero − aproximación)/verdadero|·100   y   εa = |(nueva − anterior)/nueva|·100
Copia la tabla: términos, aproximación, εt y εa. Se detiene cuando εa < 0.05 % (con 6 términos).
""")

BISECCION = "Pulsa «Resolver por bisección» (criterio «εa % < εs» ya elegido)."
_PAPEL_BISECCION = """
{f} en [{a}, {b}],  εs = {tol} %
1) Continua en el intervalo y f({a})·f({b}) < 0 → se puede aplicar bisección.
2) xr = (xl + xu)/2;  si f(xl)·f(xr) < 0 la raíz está en [xl, xr]; si no, en [xr, xu].
3) εa = |(xr nuevo − xr anterior)/xr nuevo|·100 % (desde la 2.ª iteración); parar cuando εa < εs.
Copia la tabla (xl, xu, xr, f(xl), f(xu), f(xr), signo y εa) y la raíz aproximada xr.
"""
for n, f, txt, a, b in [
    (109, "x**3 - 2*x - 5", "f(x) = x³ − 2x − 5", 2, 3),
    (110, "x**3 + x - 1", "f(x) = x³ + x − 1", 0, 1),
    (111, "exp(x) - 3*x", "f(x) = eˣ − 3x", 0, 1),
    (112, "x**4 - x - 10", "f(x) = x⁴ − x − 10", 1, 2),
]:
    _ej(n, "metodos_numericos", [biseccion(f, a, b, "0.01")], BISECCION,
        _PAPEL_BISECCION.format(f=txt, a=a, b=b, tol="0.01"))
_ej(113, "metodos_numericos", [biseccion("x**3 - 4*x - 1", 2, 3, "0.01", 5)], BISECCION,
    _PAPEL_BISECCION.format(f="f(x) = x³ − 4x − 1", a=2, b=3, tol="0.01")
    + "\nSolo 5 iteraciones (máximo = 5): mira si en la 5.ª ya se cumple εa < 0.01 %; si no, dilo y escribe xr.")
for n, f, txt, a, b in [
    (114, "x**3 - x - 2", "f(x) = x³ − x − 2", 1, 2),
    (115, "x**4 - 5*x**2 + 4", "f(x) = x⁴ − 5x² + 4", "0.6", "1.2"),
    (116, "x**3 + 4*x**2 - 10", "f(x) = x³ + 4x² − 10", 1, 2),
]:
    _ej(n, "metodos_numericos", [biseccion(f, a, b, "1.5", 6)], BISECCION,
        _PAPEL_BISECCION.format(f=txt, a=a, b=b, tol="1.5")
        + "\nCriterio del examen: máximo 6 iteraciones; incluye la columna del signo de f(xl)·f(xr).")

NEWTON = "Pulsa «Calcular» y mira la pestaña «Iteraciones»."
_PAPEL_NEWTON = """
{f},  x₀ = {x0},  εs = {tol} %
Derivada: {d}   (comprueba que f'(x₀) ≠ 0 antes de empezar)
Fórmula: xᵢ₊₁ = xᵢ − f(xᵢ)/f'(xᵢ);   εa = |(xᵢ₊₁ − xᵢ)/xᵢ₊₁|·100 %
Copia la tabla (i, xᵢ, f(xᵢ), f'(xᵢ), xᵢ₊₁, εa) con 6 decimales y señala la iteración donde εa < εs.
"""
for n, f, txt, d, x0, tol in [
    (117, "x**3 - x - 2", "f(x) = x³ − x − 2", "f'(x) = 3x² − 1", "1.5", "0.01"),
    (118, "x**3 - 2*x - 5", "f(x) = x³ − 2x − 5", "f'(x) = 3x² − 2", "2", "0.01"),
    (119, "exp(-x) - x", "f(x) = e⁻ˣ − x", "f'(x) = −e⁻ˣ − 1", "0", "0.01"),
    (120, "x**10 - 1", "f(x) = x¹⁰ − 1", "f'(x) = 10x⁹", "1.1", "0.01"),
    (121, "x**5 - 4*x**4 + 5*x**3 - 6*x + 4", "f(x) = x⁵ − 4x⁴ + 5x³ − 6x + 4",
     "f'(x) = 5x⁴ − 16x³ + 15x² − 6", "-1.25", "0.01"),
    (123, "cos(x) - x", "f(x) = cos(x) − x  (radianes)", "f'(x) = −sen(x) − 1", "0.5", "0.001"),
    (124, "cos(x) - x", "f(x) = cos(x) − x  (radianes)", "f'(x) = −sen(x) − 1", "1", "0.0001"),
    (125, "x**2 - 5", "f(x) = x² − 5   (√5 es su raíz positiva)", "f'(x) = 2x", "2", "0.0001"),
]:
    _ej(n, "metodos_numericos", [newton(f, x0, tol)], NEWTON,
        _PAPEL_NEWTON.format(f=txt, x0=x0, tol=tol, d=d))
_ej(122, "metodos_numericos", [newton("x**3 - 2*x - 5", "2", "0.0001", 3)], NEWTON, """
f(x) = x³ − 2x − 5,  x₀ = 2,  solo 3 iteraciones (máximo = 3).
Derivada: f'(x) = 3x² − 2.  Fórmula: xᵢ₊₁ = xᵢ − f(xᵢ)/f'(xᵢ)
En cada fila: error absoluto |xᵢ₊₁ − xᵢ| (réstalo de la tabla) y εa = |(xᵢ₊₁ − xᵢ)/xᵢ₊₁|·100 %.
Iteración 1 a mano: x₁ = 2 − (−1)/10 = 2.1  →  |x₁ − x₀| = 0.1,  εa = 0.1/2.1·100 = 4.761905 %
""")

_PAPEL_ITERATIVO = """
{metodo} con x⁽⁰⁾ = (0, 0, 0) y εs = {tol} % (criterio: εa de CADA variable < εs).
Sistema:
{sistema}
1) Dominancia diagonal: |a₁₁| > |a₁₂| + |a₁₃|, etc. en cada fila (la calculadora lo muestra) → converge.
2) Despejes: x₁ = (b₁ − a₁₂x₂ − a₁₃x₃)/a₁₁, …
{idea}
Copia la tabla de la pestaña «{metodo}»: valores de x₁, x₂, x₃ y su εa en cada iteración.
"""
SISTEMAS_ITERATIVOS = {
    (126, 127): ([[10, 2, -1], [-3, -6, 2], [1, 1, 5]], [27, "-61.5", "-21.5"], "5"),
    (128, 129): ([[15, -3, -1], [-3, 18, -6], [-4, -1, 12]], [3800, 1200, 2350], "5"),
    (130, 131): ([[4, -1, 1], [4, -8, 1], [-2, 1, 5]], [7, -21, 15], "1"),
}
for (n_gs, n_j), (A, b, tol) in SISTEMAS_ITERATIVOS.items():
    for n, metodo, idea in (
        (n_gs, "Gauss-Seidel", "3) Gauss-Seidel usa de inmediato los valores YA actualizados en la misma iteración."),
        (n_j, "Jacobi", "3) Jacobi usa solo los valores de la iteración ANTERIOR."),
    ):
        _ej(n, "iterativos", [iterativo(A, b, tol, metodo)],
            f"Pulsa «Resolver con ambos métodos» y lee la pestaña «{metodo}».",
            _PAPEL_ITERATIVO.format(metodo=metodo, tol=tol, sistema=ecuaciones(A, [Fraction(v) for v in b]),
                                    idea=idea))


def obtener(numero):
    """Datos listos del ejercicio, o None si el número no existe."""
    return EJERCICIOS.get(numero)
