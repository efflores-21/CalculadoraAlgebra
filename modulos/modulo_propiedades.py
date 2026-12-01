"""
Pantalla de propiedades de matrices: producto, transposición, inversa y determinantes.

Unidad II, Álgebra de matrices [P3 · P5]. Incluye la linealidad del producto
matriz-vector, ejemplos de no conmutatividad, cancelación y producto nulo, y los
criterios de invertibilidad.
Autores: Grupo 6 (Franklin Callejas, Daniella Rocha, Elías Flores, Daris Mayorga, Yaritza Reyes).
"""

from fractions import Fraction

import customtkinter as ctk

from backend.matriz import formatear_valor
from backend.propiedades import verificar_propiedades
from backend.eliminacion import eliminacion_con_pasos
from backend.matrices import determinante_triangular, invertir_gauss_jordan
from backend.operaciones_matriciales import (
    multiplicar_escalar_matriz,
    multiplicar_matrices,
    suma_matrices,
    transponer_matriz,
)
from modulos._comun import (
    COLOR,
    MarcoDesplazable,
    Panel,
    TarjetaResultado,
    llenar,
    boton_primario,
    boton_secundario,
    crear_controles,
    crear_estructura,
    entrada_numero,
    etiqueta,
    fuente_mono,
    formatear_matriz,
    formatear_vector,
    leer_entero,
    leer_fraccion,
    mensaje_error,
    reemplazar_texto,
    reiniciar_celdas,
    subtitulo,
)


def _explicar_suma_vectores(u, v, resultado):
    """Desglosa una suma componente a componente usando el resultado exacto."""
    return "\n".join(
        f"    Componente {indice}: {formatear_valor(a)} + "
        f"{formatear_valor(b)} = {formatear_valor(r)}"
        for indice, (a, b, r) in enumerate(zip(u, v, resultado), start=1)
    )


def _explicar_producto_matriz_vector(A, vector, resultado, nombre):
    """Presenta cada producto fila-vector y su suma exacta del backend."""
    lineas = []
    for indice_fila, (fila, valor) in enumerate(zip(A, resultado), start=1):
        productos = [a * x for a, x in zip(fila, vector)]
        desarrollo = "; ".join(
            f"({formatear_valor(a)})({formatear_valor(x)}) = "
            f"{formatear_valor(producto)}"
            for a, x, producto in zip(fila, vector, productos)
        )
        suma = formatear_valor(productos[0])
        for producto in productos[1:]:
            if producto < 0:
                suma += f" - {formatear_valor(-producto)}"
            else:
                suma += f" + {formatear_valor(producto)}"
        lineas.append(
            f"    Componente {indice_fila}: {nombre}: productos: {desarrollo}; "
            f"suma: {suma} = {formatear_valor(valor)}"
        )
    return "\n".join(lineas)


def _explicar_escalado(escalar, vector, resultado):
    """Muestra las multiplicaciones escalares y los resultados del backend."""
    return "\n".join(
        f"    Componente {indice}: ({formatear_valor(escalar)})"
        f"({formatear_valor(valor)}) = {formatear_valor(resultado[indice - 1])}"
        for indice, valor in enumerate(vector, start=1)
    )


def _dimensiones_matriz(matriz):
    """Devuelve filas y columnas de una matriz no vacía ya validada."""
    return len(matriz), len(matriz[0])


def _explicar_producto_matrices(nombre, izquierda, derecha, resultado):
    """Desglosa las entradas de un producto y reutiliza su matriz resultante."""
    filas, comunes = _dimensiones_matriz(izquierda)
    filas_derecha, columnas = _dimensiones_matriz(derecha)
    lineas = [
        f"{nombre}: ({filas}×{comunes}) · ({filas_derecha}×{columnas}) "
        f"= ({filas}×{columnas})"
    ]
    for i in range(filas):
        for j in range(columnas):
            productos = [izquierda[i][k] * derecha[k][j] for k in range(comunes)]
            terminos = "; ".join(
                f"({formatear_valor(izquierda[i][k])})·"
                f"({formatear_valor(derecha[k][j])}) = "
                f"{formatear_valor(productos[k])}"
                for k in range(comunes)
            )
            suma = formatear_valor(productos[0])
            for producto in productos[1:]:
                if producto < 0:
                    suma += f" - {formatear_valor(-producto)}"
                else:
                    suma += f" + {formatear_valor(producto)}"
            lineas.append(
                f"  Entrada ({i + 1},{j + 1}): {terminos}; "
                f"suma: {suma} = {formatear_valor(resultado[i][j])}"
            )
    return "\n".join(lineas)


def _explicar_comparacion_matrices(izquierda, derecha):
    """Compara dos matrices entrada por entrada con valores exactos."""
    return "\n".join(
        f"  Entrada ({i + 1},{j + 1}): {formatear_valor(a)} = "
        f"{formatear_valor(b)}"
        for i, (fila_a, fila_b) in enumerate(zip(izquierda, derecha))
        for j, (a, b) in enumerate(zip(fila_a, fila_b))
    )


def _explicar_suma_matrices(nombre, izquierda, derecha, resultado):
    """Desarrolla una suma matricial por entradas usando su resultado calculado."""
    filas, columnas = _dimensiones_matriz(izquierda)
    lineas = [f"{nombre}: matrices de {filas}×{columnas}"]
    for i in range(filas):
        for j in range(columnas):
            lineas.append(
                f"  Entrada ({i + 1},{j + 1}): "
                f"{formatear_valor(izquierda[i][j])} + "
                f"{formatear_valor(derecha[i][j])} = "
                f"{formatear_valor(resultado[i][j])}"
            )
    return "\n".join(lineas)


def _explicar_transposicion_producto(A, B, pasos, lado_izq, lado_der, coincide):
    """Explica (AB)^T = B^T A^T reutilizando los resultados ya calculados."""
    resultados = dict(pasos)
    producto = resultados["AB"]
    transpuesta_producto = resultados["(AB)ᵀ"]
    transpuesta_b = resultados["Bᵀ"]
    transpuesta_a = resultados["Aᵀ"]
    producto_transpuestas = resultados["BᵀAᵀ"]
    m, n = _dimensiones_matriz(A)
    filas_b, p = _dimensiones_matriz(B)

    lineas = [
        f"Dimensiones: A es {m}×{n} y B es {filas_b}×{p}. "
        f"El producto AB es compatible porque columnas(A) = {n} = filas(B).",
        f"Por tanto, AB es {m}×{p}; (AB)ᵀ es {p}×{m}; "
        f"Bᵀ es {p}×{filas_b}; Aᵀ es {n}×{m}; y BᵀAᵀ es {p}×{m}.",
        "Resultados intermedios calculados:",
    ]
    for nombre, matriz in pasos:
        lineas.extend([f"{nombre} =", formatear_matriz(matriz)])

    lineas.extend([
        "Desarrollo del lado izquierdo: primero calculamos AB por fila y columna.",
        _explicar_producto_matrices("AB", A, B, producto),
        "Transponer intercambia los índices: la entrada (i,j) de AB pasa "
        "a la posición (j,i) de (AB)ᵀ.",
    ])
    for i in range(len(producto)):
        for j in range(len(producto[0])):
            lineas.append(
                f"  (AB)[{i + 1},{j + 1}] = "
                f"{formatear_valor(producto[i][j])}; "
                f"(AB)ᵀ[{j + 1},{i + 1}] = "
                f"{formatear_valor(transpuesta_producto[j][i])}"
            )

    lineas.extend([
        "Desarrollo del lado derecho: al multiplicar Bᵀ por Aᵀ, "
        "cada entrada se obtiene con productos fila por columna.",
        _explicar_producto_matrices(
            "BᵀAᵀ", transpuesta_b, transpuesta_a, producto_transpuestas
        ),
        "Comparación entrada por entrada de (AB)ᵀ y BᵀAᵀ:",
    ])
    diferencias = []
    for i, (fila_izq, fila_der) in enumerate(
        zip(lado_izq, lado_der), start=1
    ):
        for j, (valor_izq, valor_der) in enumerate(
            zip(fila_izq, fila_der), start=1
        ):
            if valor_izq == valor_der:
                lineas.append(
                    f"  Entrada ({i},{j}): {formatear_valor(valor_izq)} = "
                    f"{formatear_valor(valor_der)} (coinciden)"
                )
            else:
                diferencias.append((i, j, valor_izq, valor_der))
                lineas.append(
                    f"  Entrada ({i},{j}): {formatear_valor(valor_izq)} ≠ "
                    f"{formatear_valor(valor_der)} (difieren)"
                )
    if coincide and not diferencias:
        lineas.append(
            "Conclusión: (AB)ᵀ = BᵀAᵀ se cumple para las matrices ingresadas. "
            "Este cálculo ilustra la identidad, pero no es por sí solo una "
            "demostración universal."
        )
    else:
        lineas.append(
            "Conclusión: la identidad no coincide para estas matrices ingresadas. "
            "Se señalan arriba las posiciones y los valores diferentes."
        )
    return "\n".join(lineas)


def _explicar_transposicion_suma(A, B, pasos, lado_izq, lado_der, coincide):
    """Desarrolla (A+B)^T = A^T+B^T con los resultados ya calculados."""
    resultados = dict(pasos)
    suma = resultados["A + B"]
    transpuesta_suma = resultados["(A + B)ᵀ"]
    transpuesta_a = resultados["Aᵀ"]
    transpuesta_b = resultados["Bᵀ"]
    suma_transpuestas = resultados["Aᵀ + Bᵀ"]
    filas, columnas = _dimensiones_matriz(A)

    lineas = [
        f"Dimensiones: A y B son ambas {filas}×{columnas}; "
        "la suma está definida porque tienen el mismo tamaño.",
        f"A+B es {filas}×{columnas} y (A+B)ᵀ es {columnas}×{filas}. "
        f"Aᵀ y Bᵀ son ambas {columnas}×{filas}; su suma también es "
        f"{columnas}×{filas}.",
        "Resultados intermedios calculados:",
    ]
    for nombre, matriz in pasos:
        lineas.extend([f"{nombre} =", formatear_matriz(matriz)])

    lineas.extend([
        "Lado izquierdo: sumamos A+B entrada por entrada.",
        _explicar_suma_matrices("A+B", A, B, suma),
        "Al transponer, la entrada de posición (i,j) pasa a (j,i). "
        "Así se forma (A+B)ᵀ con las entradas de la suma anterior:",
    ])
    for i in range(filas):
        for j in range(columnas):
            lineas.append(
                f"  (A+B)[{i + 1},{j + 1}] = "
                f"{formatear_valor(suma[i][j])}; "
                f"(A+B)ᵀ[{j + 1},{i + 1}] = "
                f"{formatear_valor(transpuesta_suma[j][i])}"
            )

    lineas.extend([
        f"Lado derecho: Aᵀ y Bᵀ son matrices de {columnas}×{filas}; "
        "sumamos sus entradas correspondientes:",
        _explicar_suma_matrices(
            "Aᵀ+Bᵀ", transpuesta_a, transpuesta_b, suma_transpuestas
        ),
        "Comparación entrada por entrada de (A+B)ᵀ y Aᵀ+Bᵀ:",
        _comparar_matrices_distributividad(lado_izq, lado_der),
    ])
    if coincide:
        lineas.append(
            "Conclusión: (A+B)ᵀ = Aᵀ+Bᵀ se verifica para las matrices "
            "ingresadas. Este ejemplo numérico no constituye por sí solo "
            "una demostración universal."
        )
    else:
        lineas.append(
            "Conclusión: la identidad no coincide para estas matrices "
            "ingresadas; las posiciones y valores diferentes aparecen "
            "en la comparación."
        )
    return "\n".join(lineas)


def _comparar_matrices_distributividad(izquierda, derecha):
    """Explicita coincidencias y diferencias entre las entradas de ambos lados."""
    lineas = []
    for i, (fila_izquierda, fila_derecha) in enumerate(
        zip(izquierda, derecha), start=1
    ):
        for j, (a, b) in enumerate(zip(fila_izquierda, fila_derecha), start=1):
            estado = "coinciden" if a == b else "difieren"
            signo = "=" if a == b else "≠"
            lineas.append(
                f"  Entrada ({i},{j}): {formatear_valor(a)} {signo} "
                f"{formatear_valor(b)} ({estado})"
            )
    return "\n".join(lineas)


TEOREMAS_TRANSPOSICION = (
    "(Aᵀ)ᵀ = A",
    "(A + B)ᵀ = Aᵀ + Bᵀ",
    "(cA)ᵀ = cAᵀ",
    "(AB)ᵀ = BᵀAᵀ",
    "(r(A + B))ᵀ = r(Aᵀ + Bᵀ)",
)

TEOREMAS_INVERSA_DETERMINANTE = (
    "(A⁻¹)⁻¹ = A",
    "(AB)⁻¹ = B⁻¹A⁻¹",
    "(Aᵀ)⁻¹ = (A⁻¹)ᵀ",
    "det(Aᵀ) = det(A)",
    "det(AB) = det(A)det(B)",
    "det(A⁻¹) = 1/det(A)",
)

TEOREMAS_PRODUCTO = (
    "Asociatividad: A(BC) = (AB)C",
    "Distributividad izquierda: A(B+C) = AB+AC",
    "Distributividad derecha: (A+B)C = AC+BC",
    "Identidad: AI = IA = A",
    "No conmutatividad: comparar AB y BA",
    "Cancelación: comprobar AB = AC con B ≠ C",
    "Producto nulo: AB = 0 no implica A = 0 o B = 0",
)


def calcular_teorema_producto(teorema, A, B=None, C=None):
    """Calcula los pasos y la conclusión de un ejercicio de producto matricial."""
    pasos = []

    def producto(nombre, izquierda, derecha):
        try:
            resultado = multiplicar_matrices(izquierda, derecha)
        except ValueError as error:
            raise ValueError(f"No se puede calcular {nombre}: {error}") from error
        pasos.append((nombre, resultado))
        return resultado

    def suma(nombre, izquierda, derecha):
        try:
            resultado = suma_matrices(izquierda, derecha)
        except ValueError as error:
            raise ValueError(f"No se puede calcular {nombre}: {error}") from error
        pasos.append((nombre, resultado))
        return resultado

    if teorema == TEOREMAS_PRODUCTO[0]:
        if B is None or C is None:
            raise ValueError("Ingrese las matrices B y C para verificar asociatividad.")
        ab = producto("AB", A, B)
        izquierda = producto("(AB)C", ab, C)
        bc = producto("BC", B, C)
        derecha = producto("A(BC)", A, bc)
        nombre_izq, nombre_der = "(AB)C", "A(BC)"
        coincide = izquierda == derecha
        conclusion = (
            "Para las matrices ingresadas, ambos lados coinciden. "
            "La asociatividad general se debe a la asociatividad del producto "
            "de escalares y a que se pueden reagrupar las sumas finitas."
            if coincide else "Los resultados de este cálculo no coinciden."
        )
    elif teorema == TEOREMAS_PRODUCTO[1]:
        if B is None or C is None:
            raise ValueError("Ingrese las matrices B y C para verificar distributividad.")
        suma_bc = suma("B + C", B, C)
        izquierda = producto("A(B+C)", A, suma_bc)
        ab = producto("AB", A, B)
        ac = producto("AC", A, C)
        derecha = suma("AB + AC", ab, ac)
        nombre_izq, nombre_der = "A(B+C)", "AB+AC"
        coincide = izquierda == derecha
        conclusion = (
            "A(B+C) y AB+AC coinciden para las matrices ingresadas."
            if coincide else "A(B+C) y AB+AC no coinciden para las matrices ingresadas."
        )
    elif teorema == TEOREMAS_PRODUCTO[2]:
        if B is None or C is None:
            raise ValueError("Ingrese las matrices A, B y C para verificar distributividad.")
        suma_ab = suma("A + B", A, B)
        izquierda = producto("(A+B)C", suma_ab, C)
        ac = producto("AC", A, C)
        bc = producto("BC", B, C)
        derecha = suma("AC + BC", ac, bc)
        nombre_izq, nombre_der = "(A+B)C", "AC+BC"
        coincide = izquierda == derecha
        conclusion = (
            "(A+B)C y AC+BC coinciden para las matrices ingresadas."
            if coincide else "(A+B)C y AC+BC no coinciden para las matrices ingresadas."
        )
    elif teorema == TEOREMAS_PRODUCTO[3]:
        filas, columnas = len(A), len(A[0])
        identidad_filas = [[Fraction(int(i == j)) for j in range(filas)] for i in range(filas)]
        identidad_columnas = [
            [Fraction(int(i == j)) for j in range(columnas)]
            for i in range(columnas)
        ]
        izquierda = producto("AI", A, identidad_columnas)
        derecha = producto("IA", identidad_filas, A)
        nombre_izq, nombre_der = "AI", "IA"
        coincide = izquierda == A and derecha == A
        pasos.append(("A", A))
        conclusion = "AI = IA = A se cumple." if coincide else "No coinciden todos los productos con A."
    elif teorema == TEOREMAS_PRODUCTO[4]:
        if B is None:
            raise ValueError("Ingrese la matriz B para comparar AB y BA.")
        if len(A) != len(A[0]) or len(B) != len(B[0]) or len(A) != len(B):
            raise ValueError(
                "Para comparar AB con BA, A y B deben ser cuadradas del mismo orden; "
                "así ambos productos tienen las mismas dimensiones."
            )
        izquierda = producto("AB", A, B)
        derecha = producto("BA", B, A)
        nombre_izq, nombre_der = "AB", "BA"
        coincide = izquierda != derecha
        conclusion = (
            "Este ejemplo muestra que AB ≠ BA."
            if coincide else "Estas matrices conmutan; cargue otro ejemplo para mostrar AB ≠ BA."
        )
    elif teorema == TEOREMAS_PRODUCTO[5]:
        if B is None or C is None:
            raise ValueError("Ingrese las matrices B y C para comprobar la cancelación.")
        izquierda = producto("AB", A, B)
        derecha = producto("AC", A, C)
        nombre_izq, nombre_der = "AB", "AC"
        b_distinta_c = B != C
        coincide = izquierda == derecha and b_distinta_c
        pasos.append(("B", B))
        pasos.append(("C", C))
        conclusion = (
            "Contraejemplo: AB = AC, pero B ≠ C; no se puede cancelar A en general."
            if coincide else
            ("AB = AC, pero B = C; cambie B o C para obtener un contraejemplo."
             if izquierda == derecha else
             "AB ≠ AC; estos datos no forman un contraejemplo de cancelación.")
        )
    elif teorema == TEOREMAS_PRODUCTO[6]:
        if B is None:
            raise ValueError("Ingrese la matriz B para comprobar el producto nulo.")
        izquierda = producto("AB", A, B)
        derecha = [
            [Fraction(0) for _ in range(len(izquierda[0]))]
            for _ in range(len(izquierda))
        ]
        a_no_nula = any(valor != 0 for fila in A for valor in fila)
        b_no_nula = any(valor != 0 for fila in B for valor in fila)
        coincide = izquierda == derecha and a_no_nula and b_no_nula
        nombre_izq, nombre_der = "AB", "0"
        pasos.extend([("A", A), ("B", B)])
        conclusion = (
            "Contraejemplo confirmado: AB = 0 aunque A ≠ 0 y B ≠ 0."
            if coincide else
            "Estos datos no muestran el contraejemplo: se requiere AB = 0 y A, B no nulas."
        )
    else:
        raise ValueError("Seleccione una propiedad del producto válida.")

    return pasos, nombre_izq, izquierda, nombre_der, derecha, coincide, conclusion


def analizar_criterios_invertibilidad(A):
    """Evalúa determinante, pivotes y dependencia usando eliminación exacta."""
    if not A or any(len(fila) != len(A) for fila in A):
        raise ValueError("Los criterios de invertibilidad requieren una matriz cuadrada no vacía.")
    determinante, pasos_determinante = determinante_triangular(A)
    n = len(A)
    aumentada = [list(fila) + [Fraction(0)] for fila in A]
    escalonada, rango, pasos_eliminacion = eliminacion_con_pasos(
        aumentada, metodo="gauss"
    )
    columnas_pivote = [
        next(columna + 1 for columna in range(n) if fila[columna] != 0)
        for fila in escalonada
        if any(fila[columna] != 0 for columna in range(n))
    ]
    determinante_no_nulo = determinante != 0
    pivote_en_cada_columna = rango == n
    columnas_independientes = pivote_en_cada_columna
    inversa = None
    pasos_inversa = []
    producto_a_inversa = None
    producto_inversa_a = None
    if determinante_no_nulo:
        inversa, pasos_inversa = invertir_gauss_jordan(A)
        identidad = [
            [Fraction(int(i == j)) for j in range(n)] for i in range(n)
        ]
        producto_a_inversa = multiplicar_matrices(A, inversa)
        producto_inversa_a = multiplicar_matrices(inversa, A)
        inversa_derecha = producto_a_inversa == identidad
        inversa_izquierda = producto_inversa_a == identidad
    else:
        inversa_izquierda = inversa_derecha = False
    solucion_unica_para_todo_b = pivote_en_cada_columna
    transformacion_inyectiva = columnas_independientes
    transformacion_sobreyectiva = rango == n
    return {
        "determinante": determinante,
        "pasos_determinante": pasos_determinante,
        "pasos_eliminacion": pasos_eliminacion,
        "matriz_escalonada": escalonada,
        "rango": rango,
        "columnas_pivote": columnas_pivote,
        "determinante_no_nulo": determinante_no_nulo,
        "pivote_en_cada_columna": pivote_en_cada_columna,
        "columnas_independientes": columnas_independientes,
        "solucion_unica_para_todo_b": solucion_unica_para_todo_b,
        "transformacion_inyectiva": transformacion_inyectiva,
        "transformacion_sobreyectiva": transformacion_sobreyectiva,
        "inversa_izquierda": inversa_izquierda,
        "inversa_derecha": inversa_derecha,
        "inversa": inversa,
        "pasos_inversa": pasos_inversa,
        "producto_a_inversa": producto_a_inversa,
        "producto_inversa_a": producto_inversa_a,
        "invertible": (
            determinante_no_nulo
            and pivote_en_cada_columna
            and solucion_unica_para_todo_b
            and transformacion_inyectiva
            and transformacion_sobreyectiva
            and inversa_izquierda
            and inversa_derecha
        ),
    }


def calcular_teorema_transposicion(teorema, A, B=None, c=None):
    """Calcula ambos lados de una identidad de transposición y sus pasos."""
    pasos = []
    if teorema == TEOREMAS_TRANSPOSICION[0]:
        transpuesta = transponer_matriz(A)
        izquierda = transponer_matriz(transpuesta)
        derecha = A
        pasos.extend([("Aᵀ", transpuesta), ("(Aᵀ)ᵀ", izquierda)])
        lado_izquierdo, lado_derecho = "(Aᵀ)ᵀ", "A"
    elif teorema == TEOREMAS_TRANSPOSICION[1]:
        suma = suma_matrices(A, B)
        izquierda = transponer_matriz(suma)
        transpuesta_a = transponer_matriz(A)
        transpuesta_b = transponer_matriz(B)
        derecha = suma_matrices(transpuesta_a, transpuesta_b)
        pasos.extend([("A + B", suma), ("(A + B)ᵀ", izquierda),
                      ("Aᵀ", transpuesta_a), ("Bᵀ", transpuesta_b),
                      ("Aᵀ + Bᵀ", derecha)])
        lado_izquierdo, lado_derecho = "(A + B)ᵀ", "Aᵀ + Bᵀ"
    elif teorema == TEOREMAS_TRANSPOSICION[2]:
        escalada = multiplicar_escalar_matriz(c, A)
        izquierda = transponer_matriz(escalada)
        transpuesta = transponer_matriz(A)
        derecha = multiplicar_escalar_matriz(c, transpuesta)
        pasos.extend([("cA", escalada), ("(cA)ᵀ", izquierda),
                      ("Aᵀ", transpuesta), ("cAᵀ", derecha)])
        lado_izquierdo, lado_derecho = "(cA)ᵀ", "cAᵀ"
    elif teorema == TEOREMAS_TRANSPOSICION[3]:
        producto = multiplicar_matrices(A, B)
        izquierda = transponer_matriz(producto)
        transpuesta_b = transponer_matriz(B)
        transpuesta_a = transponer_matriz(A)
        derecha = multiplicar_matrices(transpuesta_b, transpuesta_a)
        pasos.extend([("AB", producto), ("(AB)ᵀ", izquierda),
                      ("Bᵀ", transpuesta_b), ("Aᵀ", transpuesta_a),
                      ("BᵀAᵀ", derecha)])
        lado_izquierdo, lado_derecho = "(AB)ᵀ", "BᵀAᵀ"
    elif teorema == TEOREMAS_TRANSPOSICION[4]:
        # Combina las dos propiedades: (A + B)ᵀ = Aᵀ + Bᵀ y (rM)ᵀ = rMᵀ.
        suma = suma_matrices(A, B)
        escalada = multiplicar_escalar_matriz(c, suma)
        izquierda = transponer_matriz(escalada)
        transpuesta_a, transpuesta_b = transponer_matriz(A), transponer_matriz(B)
        suma_transpuestas = suma_matrices(transpuesta_a, transpuesta_b)
        derecha = multiplicar_escalar_matriz(c, suma_transpuestas)
        pasos.extend([("A + B", suma), ("r(A + B)", escalada), ("(r(A + B))ᵀ", izquierda),
                      ("Aᵀ", transpuesta_a), ("Bᵀ", transpuesta_b),
                      ("Aᵀ + Bᵀ", suma_transpuestas), ("r(Aᵀ + Bᵀ)", derecha)])
        lado_izquierdo, lado_derecho = "(r(A + B))ᵀ", "r(Aᵀ + Bᵀ)"
    else:
        raise ValueError("Seleccione un teorema de transposición válido.")
    return pasos, lado_izquierdo, izquierda, lado_derecho, derecha, izquierda == derecha


def calcular_teorema_inversa_determinante(teorema, A, B=None):
    """Evalúa una identidad de inversas o determinantes y devuelve su traza."""
    pasos = []

    def determinante(nombre, matriz):
        valor, traza = determinante_triangular(matriz)
        pasos.extend((f"{nombre}: {descripcion}", estado) for descripcion, estado in traza)
        return valor

    def exigir_invertible(nombre, matriz):
        valor = determinante(nombre, matriz)
        if valor == 0:
            raise ValueError(f"{nombre} es singular (det={formatear_valor(valor)}); no tiene inversa.")
        return valor

    def inversa(nombre, matriz):
        resultado, traza = invertir_gauss_jordan(matriz)
        pasos.extend((f"{nombre}: {descripcion}", estado) for descripcion, estado in traza)
        return resultado

    if teorema == TEOREMAS_INVERSA_DETERMINANTE[0]:
        exigir_invertible("A", A)
        inversa_a = inversa("A⁻¹", A)
        izquierda = inversa("(A⁻¹)⁻¹", inversa_a)
        derecha = A
        nombre_izq, nombre_der = "(A⁻¹)⁻¹", "A"
    elif teorema == TEOREMAS_INVERSA_DETERMINANTE[1]:
        if not B:
            raise ValueError("Ingrese la matriz B.")
        if len(A) != len(B):
            raise ValueError(
                "Para (AB)⁻¹, A y B deben ser cuadradas del mismo orden."
            )
        exigir_invertible("A", A)
        exigir_invertible("B", B)
        producto = multiplicar_matrices(A, B)
        izquierda = inversa("(AB)⁻¹", producto)
        inversa_b = inversa("B⁻¹", B)
        inversa_a = inversa("A⁻¹", A)
        derecha = multiplicar_matrices(inversa_b, inversa_a)
        pasos.append(("B⁻¹A⁻¹", derecha))
        nombre_izq, nombre_der = "(AB)⁻¹", "B⁻¹A⁻¹"
    elif teorema == TEOREMAS_INVERSA_DETERMINANTE[2]:
        exigir_invertible("A", A)
        transpuesta = transponer_matriz(A)
        izquierda = inversa("(Aᵀ)⁻¹", transpuesta)
        inversa_a = inversa("A⁻¹", A)
        derecha = transponer_matriz(inversa_a)
        pasos.append(("(A⁻¹)ᵀ", derecha))
        nombre_izq, nombre_der = "(Aᵀ)⁻¹", "(A⁻¹)ᵀ"
    elif teorema == TEOREMAS_INVERSA_DETERMINANTE[3]:
        determinante_a = determinante("A", A)
        transpuesta = transponer_matriz(A)
        determinante_at = determinante("Aᵀ", transpuesta)
        izquierda, derecha = determinante_at, determinante_a
        pasos.append(("Comparación det(Aᵀ) = det(A)", None))
        nombre_izq, nombre_der = "det(Aᵀ)", "det(A)"
    elif teorema == TEOREMAS_INVERSA_DETERMINANTE[4]:
        if not B:
            raise ValueError("Ingrese la matriz B.")
        determinante_a = determinante("A", A)
        determinante_b = determinante("B", B)
        producto = multiplicar_matrices(A, B)
        determinante_ab = determinante("AB", producto)
        izquierda = determinante_ab
        derecha = determinante_a * determinante_b
        pasos.append((
            f"det(A)det(B) = {formatear_valor(determinante_a)} × "
            f"{formatear_valor(determinante_b)} = {formatear_valor(derecha)}",
            None,
        ))
        nombre_izq, nombre_der = "det(AB)", "det(A)det(B)"
    elif teorema == TEOREMAS_INVERSA_DETERMINANTE[5]:
        determinante_a = exigir_invertible("A", A)
        inversa_a = inversa("A⁻¹", A)
        izquierda = determinante("A⁻¹", inversa_a)
        derecha = Fraction(1, 1) / determinante_a
        pasos.append((
            f"1/det(A) = 1/{formatear_valor(determinante_a)} = "
            f"{formatear_valor(derecha)}",
            None,
        ))
        nombre_izq, nombre_der = "det(A⁻¹)", "1/det(A)"
    else:
        raise ValueError("Seleccione un teorema de inversas o determinantes válido.")

    return pasos, nombre_izq, izquierda, nombre_der, derecha, izquierda == derecha


class ModuloPropiedades(ctk.CTkFrame):
    """Presenta propiedades de producto, transposición, inversas y determinantes."""

    def __init__(self, master, on_back):
        """Inicializa el panel con una matriz 2x2 y vectores de dimensión 2."""
        super().__init__(master)
        self.on_back = on_back
        self.entradas_A = []
        self.entradas_u = []
        self.entradas_v = []
        self.entradas_A_transposicion = []
        self.entradas_B_transposicion = []
        self.entradas_producto = {"A": [], "B": [], "C": []}
        self.entradas_invertibilidad = []
        self.ultimo_resultado_vistas = None
        self._construir_interfaz()
        self.actualizar_entradas()
        self._actualizar_matrices_transposicion()
        self._actualizar_matrices_producto()
        self._actualizar_matriz_invertibilidad()

    def _construir_interfaz(self):
        """Construye los controles para A,u,v,c y el área de pasos."""
        zonas = crear_estructura(
            self,
            self.on_back,
            numero=7,
            titulo="Propiedades de matrices",
            descripcion="Comprueba linealidad, transposición, inversas y determinantes.",
            logo=(
                " A · B   MÓDULO: PROPIEDADES DE MATRICES\n"
                "         A(u + v) = Au + Av\n"
                "         (AB)ᵀ = BᵀAᵀ\n"
                "         det(AB) = det(A)det(B)"
            ),
            pasos=[
                "Escribe el tamaño de A (filas × columnas) y pulsa «Crear tablas». "
                "u y v tendrán tantos componentes como columnas tenga A.",
                "Llena la matriz A, los vectores u y v, y el escalar c.",
                "Pulsa «Verificar linealidad» para revisar la propiedad de A sobre u y v.",
            ],
            clave_teoremas="propiedades", ejemplo=self.cargar_ejemplo,
            indicacion="Aquí verás cada lado de las dos igualdades calculado paso "
                       "a paso y si se cumplen.",
        )
        self.resultado = zonas.resultado
        self._crear_vistas_resultado()
        contenido = zonas.contenido

        subtitulo(contenido, "Selecciona el tipo de propiedad que deseas analizar").pack(
            anchor="w", padx=10, pady=(10, 4)
        )
        self.pestanas_entrada = ctk.CTkTabview(
            contenido,
            fg_color=COLOR["suave"],
            segmented_button_fg_color=COLOR["tarjeta"],
            segmented_button_selected_color=COLOR["acento"],
            segmented_button_selected_hover_color=COLOR["hover"],
            segmented_button_unselected_color=COLOR["tarjeta"],
            text_color=COLOR["texto"],
        )
        self.pestanas_entrada.pack(fill="both", expand=True, padx=6, pady=(2, 8))
        for nombre in ("Linealidad", "Transposición", "Producto", "Criterios"):
            self.pestanas_entrada.add(nombre)
        tab_linealidad = self.pestanas_entrada.tab("Linealidad")
        tab_transposicion = self.pestanas_entrada.tab("Transposición")
        tab_producto = self.pestanas_entrada.tab("Producto")
        tab_criterios = self.pestanas_entrada.tab("Criterios")

        controles, entradas = crear_controles(
            tab_linealidad,
            [("m", "Filas de A", "2", 80), ("n", "Columnas de A", "2", 100),
             ("c", "Escalar c", "2", 80, False)],
            self.actualizar_entradas,
            texto_boton="Crear tablas",
        )
        controles.pack(anchor="w", padx=10, pady=(10, 0))
        self.entry_m, self.entry_n, self.entry_c = entradas["m"], entradas["n"], entradas["c"]

        self.panel_entradas = ctk.CTkFrame(tab_linealidad, fg_color="transparent")
        self.panel_entradas.pack(anchor="w", fill="x")
        boton_primario(tab_linealidad, "Verificar linealidad", self.verificar).pack(
            anchor="w", padx=10, pady=(10, 8)
        )

        subtitulo(tab_transposicion, "Teoremas de transposición").pack(
            anchor="w", padx=10, pady=(24, 6)
        )
        self.teorema_transposicion_var = ctk.StringVar(value=TEOREMAS_TRANSPOSICION[0])
        ctk.CTkOptionMenu(
            tab_transposicion,
            variable=self.teorema_transposicion_var,
            values=list(TEOREMAS_TRANSPOSICION),
            width=260,
        ).pack(anchor="w", padx=10, pady=(0, 8))
        controles_transposicion, entradas_transposicion = crear_controles(
            tab_transposicion,
            [("at_m", "Filas A", "2", 76), ("at_n", "Columnas A", "2", 90),
             ("bt_m", "Filas B", "2", 76), ("bt_n", "Columnas B", "2", 90),
             ("at_c", "Escalar c", "2", 76, False)],
            self._actualizar_matrices_transposicion,
            texto_boton="Crear matrices",
        )
        controles_transposicion.pack(anchor="w", padx=10, pady=(0, 8))
        self.entries_dim_transposicion = entradas_transposicion
        self.panel_matrices_transposicion = ctk.CTkFrame(
            tab_transposicion, fg_color="transparent"
        )
        self.panel_matrices_transposicion.pack(anchor="w", fill="x")
        boton_primario(
            tab_transposicion, "Verificar transposición", self.verificar_transposicion, width=250
        ).pack(anchor="w", padx=10, pady=(8, 0))

        subtitulo(tab_transposicion, "Teoremas de inversas y determinantes").pack(
            anchor="w", padx=10, pady=(24, 6)
        )
        self.teorema_inversa_determinante_var = ctk.StringVar(
            value=TEOREMAS_INVERSA_DETERMINANTE[0]
        )
        ctk.CTkOptionMenu(
            tab_transposicion,
            variable=self.teorema_inversa_determinante_var,
            values=list(TEOREMAS_INVERSA_DETERMINANTE),
            width=300,
        ).pack(anchor="w", padx=10, pady=(0, 8))
        etiqueta(
            tab_transposicion,
            "Usa las matrices A y B ingresadas arriba; A y B deben ser cuadradas "
            "cuando la igualdad lo requiera.",
            tamano=12,
        ).pack(anchor="w", padx=10, pady=(0, 8))
        boton_primario(
            tab_transposicion,
            "Verificar inversa/determinante",
            self.verificar_inversa_determinante,
            width=270,
        ).pack(anchor="w", padx=10, pady=(0, 8))

        subtitulo(tab_producto, "Propiedades del producto de matrices").pack(
            anchor="w", padx=10, pady=(24, 6)
        )
        self.teorema_producto_var = ctk.StringVar(value=TEOREMAS_PRODUCTO[0])
        ctk.CTkOptionMenu(
            tab_producto,
            variable=self.teorema_producto_var,
            values=list(TEOREMAS_PRODUCTO),
            width=370,
        ).pack(anchor="w", padx=10, pady=(0, 8))
        etiqueta(
            tab_producto,
            "Define las dimensiones de A, B y C; las compatibilidades se validan al calcular.",
            tamano=12,
        ).pack(anchor="w", padx=10, pady=(0, 6))
        controles_producto, entradas_producto = crear_controles(
            tab_producto,
            [("pa_m", "A filas", "2", 68), ("pa_n", "A cols", "2", 68),
             ("pb_m", "B filas", "2", 68), ("pb_n", "B cols", "2", 68),
             ("pc_m", "C filas", "2", 68), ("pc_n", "C cols", "2", 68)],
            self._actualizar_matrices_producto,
            texto_boton="Crear matrices",
        )
        controles_producto.pack(anchor="w", padx=10, pady=(0, 8))
        self.entries_dim_producto = entradas_producto
        self.panel_matrices_producto = ctk.CTkFrame(
            tab_producto, fg_color="transparent"
        )
        self.panel_matrices_producto.pack(anchor="w", fill="x")
        acciones_producto = ctk.CTkFrame(tab_producto, fg_color="transparent")
        acciones_producto.pack(anchor="w", padx=10, pady=(8, 0))
        boton_secundario(
            acciones_producto, "Ejemplo AB ≠ BA", self.cargar_ejemplo_no_conmutativo,
            width=150,
        ).pack(side="left", padx=(0, 6))
        boton_secundario(
            acciones_producto, "Ejemplo de cancelación", self.cargar_ejemplo_cancelacion,
            width=180,
        ).pack(side="left", padx=(0, 6))
        boton_secundario(
            acciones_producto, "Ejemplo AB = 0", self.cargar_ejemplo_producto_nulo,
            width=130,
        ).pack(side="left", padx=(0, 6))
        boton_primario(
            acciones_producto, "Verificar producto", self.verificar_producto, width=175
        ).pack(side="left")

        subtitulo(tab_criterios, "Criterios de invertibilidad").pack(
            anchor="w", padx=10, pady=(24, 6)
        )
        etiqueta(
            tab_criterios,
            "Para una matriz cuadrada: det(A) ≠ 0, pivote en cada columna y columnas independientes.",
            tamano=12,
        ).pack(anchor="w", padx=10, pady=(0, 6))
        controles_invertibilidad, entradas_invertibilidad = crear_controles(
            tab_criterios,
            [("inv_n", "Orden n", "2", 80)],
            self._actualizar_matriz_invertibilidad,
            texto_boton="Crear matriz",
        )
        controles_invertibilidad.pack(anchor="w", padx=10, pady=(0, 8))
        self.entry_orden_invertibilidad = entradas_invertibilidad["inv_n"]
        self.panel_invertibilidad = ctk.CTkFrame(
            tab_criterios, fg_color="transparent"
        )
        self.panel_invertibilidad.pack(anchor="w", fill="x")
        boton_primario(
            tab_criterios, "Analizar criterios", self.verificar_invertibilidad, width=220
        ).pack(anchor="w", padx=10, pady=(8, 0))

        boton_secundario(zonas.acciones, "Limpiar", self.limpiar, width=100, height=40).pack(
            side="right"
        )

    def _crear_vistas_resultado(self):
        """Prepara las pestañas locales sin modificar la zona compartida de resultados."""
        padre = self.resultado.master
        self.vistas_resultado = ctk.CTkFrame(padre, fg_color="transparent")
        self.vistas_resultado.grid(row=2, column=0, sticky="nsew", padx=18, pady=(0, 18))
        self.vistas_resultado.grid_remove()
        self.vistas_resultado.grid_columnconfigure(0, weight=1)
        self.vistas_resultado.grid_rowconfigure(0, weight=1)
        self.pestanas_resultado = ctk.CTkTabview(
            self.vistas_resultado,
            fg_color=COLOR["suave"],
            segmented_button_fg_color=COLOR["tarjeta"],
            segmented_button_selected_color=COLOR["acento"],
            segmented_button_selected_hover_color=COLOR["hover"],
            segmented_button_unselected_color=COLOR["tarjeta"],
            text_color=COLOR["texto"],
        )
        self.pestanas_resultado.grid(row=0, column=0, sticky="nsew")
        for nombre in ("Resumen", "Datos", "Procedimiento"):
            self.pestanas_resultado.add(nombre)
        self.tab_resumen = self.pestanas_resultado.tab("Resumen")
        self.tab_resumen.grid_columnconfigure(0, weight=1)
        self.tab_resumen.grid_rowconfigure(1, weight=1)
        self.tab_datos = self.pestanas_resultado.tab("Datos")
        self.tab_datos.grid_columnconfigure(0, weight=1)
        self.tab_datos.grid_rowconfigure(0, weight=1)
        self.tab_procedimiento = self.pestanas_resultado.tab("Procedimiento")
        self.tab_procedimiento.grid_columnconfigure(0, weight=1)
        self.tab_procedimiento.grid_rowconfigure(0, weight=1)
        self.caja_procedimiento = ctk.CTkTextbox(
            self.tab_procedimiento, font=fuente_mono(12), wrap="word",
            fg_color=COLOR["tarjeta"], text_color=COLOR["texto"],
            border_width=1, border_color=COLOR["borde"], corner_radius=10,
        )
        self.caja_procedimiento.grid(row=0, column=0, sticky="nsew", padx=8, pady=8)
        pendientes = list(self.winfo_children())
        while pendientes:
            widget = pendientes.pop()
            pendientes.extend(widget.winfo_children())
            if isinstance(widget, ctk.CTkButton) and str(widget.cget("text")).startswith("?  Cómo usar"):
                widget.configure(command=self.mostrar_guia)
                break

    @staticmethod
    def _crear_matriz_resultado(parent, nombre, matriz):
        """Muestra una matriz en celdas alineadas, con desplazamiento si hace falta."""
        if not matriz or not matriz[0]:
            return
        filas, columnas = len(matriz), len(matriz[0])
        panel = Panel(parent, titulo=nombre, descripcion=f"Dimensión: {filas} × {columnas}")
        panel.pack(fill="x", padx=8, pady=6)
        grilla = ctk.CTkFrame(panel.contenido, fg_color="transparent")
        grilla.pack(anchor="w")
        for columna in range(columnas):
            grilla.grid_columnconfigure(columna, minsize=76, weight=1)
        for i, fila in enumerate(matriz):
            grilla.grid_rowconfigure(i, minsize=36, weight=1)
            for j, valor in enumerate(fila):
                ctk.CTkLabel(
                    grilla, text=formatear_valor(valor), width=72, height=34,
                    font=fuente_mono(12), text_color=COLOR["texto"],
                    fg_color=COLOR["suave"], corner_radius=6,
                    anchor="center", justify="center",
                ).grid(row=i, column=j, sticky="nsew", padx=2, pady=2)

    def _actualizar_vistas_resultado(
        self, propiedad, conclusion, estado, matrices, vectores, procedimiento,
        detalles=(), matrices_resumen=None,
    ):
        """Organiza sin recalcular los resultados existentes en tres vistas."""
        if not hasattr(self, "vistas_resultado"):
            return
        self.ultimo_resultado_vistas = {
            "propiedad": propiedad, "conclusion": conclusion, "estado": estado,
            "matrices": list(matrices), "vectores": list(vectores),
            "detalles": list(detalles), "procedimiento": procedimiento,
        }
        for widget in self.tab_resumen.winfo_children():
            widget.destroy()
        for widget in self.tab_datos.winfo_children():
            widget.destroy()
        tarjeta = TarjetaResultado(
            self.tab_resumen, propiedad, conclusion,
            "Conclusión para las entradas utilizadas. Consulta Datos y Procedimiento "
            "para revisar las operaciones y los pasos completos.",
            estado=estado,
        )
        tarjeta.valor.configure(wraplength=340)
        tarjeta.detalle.configure(wraplength=360)
        tarjeta.grid(row=0, column=0, sticky="ew", padx=8, pady=8)
        contenido = MarcoDesplazable(self.tab_resumen, color=COLOR["tarjeta"])
        contenido.grid(row=1, column=0, sticky="nsew", padx=8, pady=(0, 8))
        seleccion_resumen = matrices_resumen
        if seleccion_resumen is None:
            seleccion_resumen = [
                (nombre, matriz) for nombre, matriz in matrices
                if nombre in {"Matriz A", "Matriz B", "Inversa A⁻¹"}
            ]
        for nombre, matriz in seleccion_resumen:
            self._crear_matriz_resultado(contenido.interior, nombre, matriz)

        datos = MarcoDesplazable(self.tab_datos, color=COLOR["tarjeta"])
        datos.grid(row=0, column=0, sticky="nsew", padx=8, pady=8)
        for nombre, matriz in matrices:
            self._crear_matriz_resultado(datos.interior, nombre, matriz)
        if vectores or detalles:
            panel = Panel(datos.interior, titulo="Vectores y valores utilizados")
            panel.pack(fill="x", padx=8, pady=6)
            for nombre, vector in vectores:
                etiqueta(panel.contenido, f"{nombre} = {formatear_vector(vector)}",
                         color="texto", justify="left", anchor="w", wraplength=480).pack(
                             anchor="w", padx=8, pady=3
                         )
            for detalle in detalles:
                etiqueta(panel.contenido, detalle, color="texto", justify="left",
                         anchor="w", wraplength=480).pack(anchor="w", padx=8, pady=3)
        self.caja_procedimiento.configure(state="normal")
        self.caja_procedimiento.delete("1.0", "end")
        self.caja_procedimiento.insert("1.0", procedimiento)
        self.caja_procedimiento.configure(state="disabled")
        self.resultado.grid_remove()
        self.resultado.respuesta.grid_remove()
        self.vistas_resultado.grid()

    def mostrar_guia(self):
        """Oculta la última presentación y vuelve a mostrar la guía compartida."""
        self.vistas_resultado.grid_remove()
        self.resultado.respuesta.grid_remove()
        reemplazar_texto(self.resultado, "")

    def _mostrar_error_propiedades(self, error):
        """Separa los errores de entrada de las comprobaciones no satisfechas."""
        if not hasattr(self, "vistas_resultado"):
            return
        mensaje = str(error)
        ModuloPropiedades._actualizar_vistas_resultado(
            self,
            "No se pudo completar la comprobación", mensaje,
            ("Error de entrada o cálculo", "error"), [], [], mensaje,
            ("Revisa los datos y las dimensiones requeridas por esta propiedad.",), [],
        )

    def _ocultar_vistas_resultado(self):
        """Restablece la guía cuando se limpian resultados o se recrean entradas."""
        if hasattr(self, "vistas_resultado"):
            self.vistas_resultado.grid_remove()
            self.ultimo_resultado_vistas = None
        if hasattr(self.resultado, "respuesta"):
            self.resultado.respuesta.grid_remove()

    def _actualizar_matrices_transposicion(self):
        """Construye A y B con las dimensiones seleccionadas para el teorema."""
        self._ocultar_vistas_resultado()
        reemplazar_texto(self.resultado, "")
        try:
            dimensiones = {
                clave: leer_entero(entrada, etiqueta_dim)
                for clave, entrada, etiqueta_dim in (
                    ("at_m", self.entries_dim_transposicion["at_m"], "Las filas de A"),
                    ("at_n", self.entries_dim_transposicion["at_n"], "Las columnas de A"),
                    ("bt_m", self.entries_dim_transposicion["bt_m"], "Las filas de B"),
                    ("bt_n", self.entries_dim_transposicion["bt_n"], "Las columnas de B"),
                )
            }
        except (ValueError, AttributeError, KeyError) as error:
            if isinstance(error, ValueError):
                mensaje_error(error)
            return
        for widget in self.panel_matrices_transposicion.winfo_children():
            widget.destroy()
        panel_a = ctk.CTkFrame(self.panel_matrices_transposicion, fg_color="transparent")
        panel_b = ctk.CTkFrame(self.panel_matrices_transposicion, fg_color="transparent")
        panel_a.pack(side="left", anchor="nw", padx=4)
        panel_b.pack(side="left", anchor="nw", padx=12)
        subtitulo(panel_a, f"Matriz A ({dimensiones['at_m']} × {dimensiones['at_n']})").pack(
            anchor="w", padx=4, pady=(8, 4)
        )
        subtitulo(panel_b, f"Matriz B ({dimensiones['bt_m']} × {dimensiones['bt_n']})").pack(
            anchor="w", padx=4, pady=(8, 4)
        )
        self.entradas_A_transposicion = self._crear_matriz(
            panel_a, dimensiones["at_m"], dimensiones["at_n"]
        )
        self.entradas_B_transposicion = self._crear_matriz(
            panel_b, dimensiones["bt_m"], dimensiones["bt_n"]
        )
        self._ajustar_altura_pestanas_entrada()

    def _actualizar_matrices_producto(self):
        """Construye las matrices A, B y C con sus dimensiones independientes."""
        self._ocultar_vistas_resultado()
        reemplazar_texto(self.resultado, "")
        try:
            dimensiones = {
                clave: leer_entero(entrada, nombre)
                for clave, entrada, nombre in (
                    ("pa_m", self.entries_dim_producto["pa_m"], "Filas de A"),
                    ("pa_n", self.entries_dim_producto["pa_n"], "Columnas de A"),
                    ("pb_m", self.entries_dim_producto["pb_m"], "Filas de B"),
                    ("pb_n", self.entries_dim_producto["pb_n"], "Columnas de B"),
                    ("pc_m", self.entries_dim_producto["pc_m"], "Filas de C"),
                    ("pc_n", self.entries_dim_producto["pc_n"], "Columnas de C"),
                )
            }
        except (ValueError, AttributeError, KeyError) as error:
            if isinstance(error, ValueError):
                mensaje_error(error)
            return
        for widget in self.panel_matrices_producto.winfo_children():
            widget.destroy()
        for nombre, fila_clave, columna_clave in (
            ("A", "pa_m", "pa_n"), ("B", "pb_m", "pb_n"),
            ("C", "pc_m", "pc_n"),
        ):
            panel = ctk.CTkFrame(self.panel_matrices_producto, fg_color="transparent")
            panel.pack(anchor="w", padx=8, pady=(3, 5))
            filas, columnas = dimensiones[fila_clave], dimensiones[columna_clave]
            subtitulo(panel, f"Matriz {nombre} ({filas} × {columnas})").pack(
                anchor="w", padx=4, pady=(4, 2)
            )
            self.entradas_producto[nombre] = self._crear_matriz(
                panel, filas, columnas
            )
        self._ajustar_altura_pestanas_entrada()

    def _cargar_matrices_ejemplo(self, teorema, matrices):
        """Ajusta las dimensiones a 2×2 y carga un ejemplo editable."""
        self.teorema_producto_var.set(teorema)
        for entrada in self.entries_dim_producto.values():
            entrada.delete(0, "end")
            entrada.insert(0, "2")
        self._actualizar_matrices_producto()
        for nombre, valores in matrices.items():
            for fila_entradas, fila_valores in zip(
                self.entradas_producto[nombre], valores
            ):
                for celda, valor in zip(fila_entradas, fila_valores):
                    celda.delete(0, "end")
                    celda.insert(0, str(valor))

    def cargar_ejemplo_no_conmutativo(self):
        """Carga matrices 2×2 con AB distinto de BA."""
        self._cargar_matrices_ejemplo(
            TEOREMAS_PRODUCTO[4],
            {"A": [[1, 1], [0, 1]], "B": [[1, 0], [1, 1]]},
        )

    def cargar_ejemplo_cancelacion(self):
        """Carga AB=AC con B distinto de C para mostrar el fallo de cancelación."""
        self._cargar_matrices_ejemplo(
            TEOREMAS_PRODUCTO[5],
            {
                "A": [[1, 0], [0, 0]],
                "B": [[1, 0], [0, 1]],
                "C": [[1, 0], [2, 0]],
            },
        )

    def cargar_ejemplo_producto_nulo(self):
        """Carga A y B no nulas cuyo producto es la matriz cero."""
        self._cargar_matrices_ejemplo(
            TEOREMAS_PRODUCTO[6],
            {
                "A": [[1, 0], [0, 0]],
                "B": [[0, 0], [1, 0]],
            },
        )

    def verificar_producto(self):
        """Muestra pasos, ambos lados y conclusión para la propiedad elegida."""
        try:
            teorema = self.teorema_producto_var.get()
            if teorema == TEOREMAS_PRODUCTO[3]:
                necesarios = ("A",)
            elif teorema in (TEOREMAS_PRODUCTO[4], TEOREMAS_PRODUCTO[6]):
                necesarios = ("A", "B")
            else:
                necesarios = ("A", "B", "C")
            matrices = {
                nombre: self._leer_matriz_transposicion(
                    self.entradas_producto[nombre], nombre
                )
                for nombre in necesarios
            }
            pasos, nombre_izq, izquierda, nombre_der, derecha, coincide, conclusion = (
                calcular_teorema_producto(
                    teorema, matrices["A"], matrices.get("B"), matrices.get("C")
                )
            )
            lineas = [f"Verificación: {teorema}", "Matrices de entrada:"]
            for nombre in necesarios:
                matriz = matrices[nombre]
                filas, columnas = _dimensiones_matriz(matriz)
                lineas.extend([
                    f"{nombre} ({filas}×{columnas}) =",
                    formatear_matriz(matriz),
                ])

            if teorema == TEOREMAS_PRODUCTO[0]:
                resultados = dict(pasos)
                ab = resultados["AB"]
                bc = resultados["BC"]
                lineas.extend([
                    "\nPropiedad: (AB)C = A(BC). El producto de matrices usa "
                    "sumas de productos de entradas; por la asociatividad de "
                    "la multiplicación escalar y el reagrupamiento de sumas "
                    "finitas, ambos agrupamientos representan la misma entrada.",
                    "En una entrada: ((AB)C)ᵢⱼ = Σₖ(Σᵣ aᵢᵣbᵣₖ)cₖⱼ "
                    "= Σᵣaᵢᵣ(Σₖ bᵣₖcₖⱼ) = (A(BC))ᵢⱼ; los índices recorren "
                    "las dimensiones compatibles de las matrices.",
                    "El desarrollo siguiente verifica esa igualdad para las "
                    "matrices ingresadas; por sí solo no es una demostración universal.",
                    "\nLado izquierdo: primero calculamos AB.",
                    _explicar_producto_matrices("AB", matrices["A"], matrices["B"], ab),
                    "AB =", formatear_matriz(ab),
                    "\nAhora multiplicamos el resultado AB por C.",
                    _explicar_producto_matrices("(AB)C", ab, matrices["C"], izquierda),
                    "(AB)C =", formatear_matriz(izquierda),
                    "\nLado derecho: primero calculamos BC.",
                    _explicar_producto_matrices("BC", matrices["B"], matrices["C"], bc),
                    "BC =", formatear_matriz(bc),
                    "\nAhora multiplicamos A por el resultado BC.",
                    _explicar_producto_matrices("A(BC)", matrices["A"], bc, derecha),
                    "A(BC) =", formatear_matriz(derecha),
                    "\nComparación entrada por entrada:",
                    _explicar_comparacion_matrices(izquierda, derecha),
                    "Conclusión para estas matrices: " + conclusion,
                ])
            elif teorema in (TEOREMAS_PRODUCTO[1], TEOREMAS_PRODUCTO[2]):
                resultados = dict(pasos)
                es_izquierda = teorema == TEOREMAS_PRODUCTO[1]
                if es_izquierda:
                    suma_entrada = resultados["B + C"]
                    suma_final = resultados["AB + AC"]
                    lineas.extend([
                        "\nDistributividad por la izquierda: A(B + C) = AB + AC.",
                        "En cada entrada, Σₖ aᵢₖ(bₖⱼ + cₖⱼ) "
                        "= Σₖ(aᵢₖbₖⱼ) + Σₖ(aᵢₖcₖⱼ): la multiplicación "
                        "escalar distribuye sobre la suma, y luego se suman "
                        "las contribuciones de cada columna.",
                        "La comprobación numérica corresponde a las matrices "
                        "ingresadas; por sí sola no demuestra la ley para todas las matrices.",
                        "\nPrimero sumamos B + C entrada por entrada.",
                        _explicar_suma_matrices("B + C", matrices["B"], matrices["C"], suma_entrada),
                        "B + C =", formatear_matriz(suma_entrada),
                        "\nLado izquierdo: calculamos A(B + C).",
                        _explicar_producto_matrices(
                            "A(B + C)", matrices["A"], suma_entrada, izquierda
                        ),
                        "A(B + C) =", formatear_matriz(izquierda),
                        "\nLado derecho: calculamos AB.",
                        _explicar_producto_matrices("AB", matrices["A"], matrices["B"], resultados["AB"]),
                        "AB =", formatear_matriz(resultados["AB"]),
                        "\nCalculamos AC.",
                        _explicar_producto_matrices("AC", matrices["A"], matrices["C"], resultados["AC"]),
                        "AC =", formatear_matriz(resultados["AC"]),
                        "\nSumamos AB + AC entrada por entrada.",
                        _explicar_suma_matrices("AB + AC", resultados["AB"], resultados["AC"], suma_final),
                        "AB + AC =", formatear_matriz(suma_final),
                    ])
                else:
                    suma_entrada = resultados["A + B"]
                    suma_final = resultados["AC + BC"]
                    lineas.extend([
                        "\nDistributividad por la derecha: (A + B)C = AC + BC.",
                        "En cada entrada, Σₖ(aᵢₖ + bᵢₖ)cₖⱼ "
                        "= Σₖ(aᵢₖcₖⱼ) + Σₖ(bᵢₖcₖⱼ): la multiplicación "
                        "escalar distribuye sobre la suma, y luego se suman "
                        "las contribuciones de cada fila.",
                        "La comprobación numérica corresponde a las matrices "
                        "ingresadas; por sí sola no demuestra la ley para todas las matrices.",
                        "\nPrimero sumamos A + B entrada por entrada.",
                        _explicar_suma_matrices("A + B", matrices["A"], matrices["B"], suma_entrada),
                        "A + B =", formatear_matriz(suma_entrada),
                        "\nLado izquierdo: calculamos (A + B)C.",
                        _explicar_producto_matrices(
                            "(A + B)C", suma_entrada, matrices["C"], izquierda
                        ),
                        "(A + B)C =", formatear_matriz(izquierda),
                        "\nLado derecho: calculamos AC.",
                        _explicar_producto_matrices("AC", matrices["A"], matrices["C"], resultados["AC"]),
                        "AC =", formatear_matriz(resultados["AC"]),
                        "\nCalculamos BC.",
                        _explicar_producto_matrices("BC", matrices["B"], matrices["C"], resultados["BC"]),
                        "BC =", formatear_matriz(resultados["BC"]),
                        "\nSumamos AC + BC entrada por entrada.",
                        _explicar_suma_matrices("AC + BC", resultados["AC"], resultados["BC"], suma_final),
                        "AC + BC =", formatear_matriz(suma_final),
                    ])
                lineas.extend([
                    "\nComparación entrada por entrada:",
                    _comparar_matrices_distributividad(izquierda, derecha),
                    "Conclusión: " + conclusion,
                ])
            else:
                lineas.append("Operaciones intermedias:")
                for descripcion, resultado in pasos:
                    lineas.extend([f"{descripcion} =", formatear_matriz(resultado), ""])
                lineas.extend([
                    f"Lado izquierdo: {nombre_izq} =", formatear_matriz(izquierda),
                    f"Lado derecho: {nombre_der} =", formatear_matriz(derecha),
                    "Criterio del ejercicio: " + ("confirmado" if coincide else "no confirmado"),
                    "Conclusión: " + conclusion,
                ])
            texto = "\n".join(lineas)
            reemplazar_texto(self.resultado, texto)
            resultados = dict(pasos)
            matrices_vista = [(f"Matriz {nombre}", matriz) for nombre, matriz in matrices.items()]
            matrices_vista.extend((nombre, matriz) for nombre, matriz in resultados.items())
            for nombre, matriz in ((nombre_izq, izquierda), (nombre_der, derecha)):
                if nombre not in resultados:
                    matrices_vista.append((nombre, matriz))
            es_contraejemplo = teorema in (TEOREMAS_PRODUCTO[4], TEOREMAS_PRODUCTO[5], TEOREMAS_PRODUCTO[6])
            estado_vista = (
                ("Contraejemplo confirmado" if coincide else "Contraejemplo no confirmado"),
                "success" if coincide else "neutral",
            ) if es_contraejemplo else (
                ("Igualdad verificada" if coincide else "Comprobación no satisfecha"),
                "success" if coincide else "warning",
            )
            resumen_vista = conclusion
            ModuloPropiedades._actualizar_vistas_resultado(
                self, teorema, resumen_vista, estado_vista, matrices_vista, [], texto,
                tuple(f"Dimensión de {nombre}: {len(matriz)} × {len(matriz[0])}"
                      for nombre, matriz in matrices.items()),
                [(f"Matriz {nombre}", matriz) for nombre, matriz in matrices.items()]
                + [(nombre_izq, izquierda), (nombre_der, derecha)],
            )
        except (ValueError, ZeroDivisionError) as error:
            mensaje_error(error)
            ModuloPropiedades._mostrar_error_propiedades(self, error)

    def _actualizar_matriz_invertibilidad(self):
        """Crea una cuadrícula cuadrada para el análisis de invertibilidad."""
        self._ocultar_vistas_resultado()
        reemplazar_texto(self.resultado, "")
        try:
            orden = leer_entero(self.entry_orden_invertibilidad, "El orden de A")
        except (ValueError, AttributeError) as error:
            if isinstance(error, ValueError):
                mensaje_error(error)
            return
        for widget in self.panel_invertibilidad.winfo_children():
            widget.destroy()
        subtitulo(self.panel_invertibilidad, f"Matriz A ({orden} × {orden})").pack(
            anchor="w", padx=8, pady=(4, 3)
        )
        self.entradas_invertibilidad = self._crear_matriz(
            self.panel_invertibilidad, orden, orden
        )
        self._ajustar_altura_pestanas_entrada()

    def verificar_invertibilidad(self):
        """Muestra los pasos y la conclusión de los tres criterios equivalentes."""
        try:
            A = self._leer_matriz_transposicion(
                self.entradas_invertibilidad, "A"
            )
            datos = analizar_criterios_invertibilidad(A)
            n = len(A)
            pivotes = set(datos["columnas_pivote"])
            sin_pivote = [columna for columna in range(1, n + 1) if columna not in pivotes]
            lineas = [
                "Criterios de invertibilidad para A:",
                formatear_matriz(A),
                "\nCálculo del determinante por triangularización:",
            ]
            for indice, (descripcion, estado) in enumerate(
                datos["pasos_determinante"], 1
            ):
                lineas.extend([f"Paso {indice}: {descripcion}", formatear_matriz(estado)])
            lineas.append(
                "\nLocalización de pivotes mediante reducción de [A|0] "
                "(la última columna es cero):"
            )
            for indice, paso in enumerate(datos["pasos_eliminacion"], 1):
                lineas.extend([
                    f"Paso {indice}: {paso['descripcion']}",
                    formatear_matriz(paso["matriz"]),
                ])
            columnas_texto = ", ".join(map(str, datos["columnas_pivote"])) or "ninguna"
            lineas.extend([
                "\nResultados de los criterios:",
                f"det(A) = {formatear_valor(datos['determinante'])}; "
                + ("det(A) ≠ 0" if datos["determinante_no_nulo"] else "det(A) = 0"),
                f"Columnas pivote: {columnas_texto} "
                f"({datos['rango']} de {n}).",
                "Hay pivote en cada columna: "
                + ("Sí" if datos["pivote_en_cada_columna"] else "No"),
                "Columnas linealmente independientes: "
                + ("Sí, porque hay un pivote en cada columna."
                   if datos["columnas_independientes"]
                   else "No, porque falta un pivote y las columnas son dependientes."),
            ])
            if sin_pivote:
                lineas.append(
                    "Columnas sin pivote: " + ", ".join(map(str, sin_pivote)) + "."
                )
            estado_si_no = lambda condicion: "Sí" if condicion else "No"
            lineas.extend([
                "Solución única de Ax=b para todo b: "
                + estado_si_no(datos["solucion_unica_para_todo_b"])
                + ("; cada columna tiene pivote, así Ax=b tiene solución única para todo b."
                   if datos["solucion_unica_para_todo_b"]
                   else "; falta un pivote, por lo que no se cumple para todo b."),
                "Transformación x ↦ Ax inyectiva: "
                + estado_si_no(datos["transformacion_inyectiva"])
                + ("; el núcleo contiene solo al vector cero."
                   if datos["transformacion_inyectiva"]
                   else "; existe una variable libre en Ax=0."),
                "Transformación x ↦ Ax sobreyectiva en Rⁿ: "
                + estado_si_no(datos["transformacion_sobreyectiva"])
                + ("; las columnas de A generan Rⁿ."
                   if datos["transformacion_sobreyectiva"]
                   else "; las columnas de A no generan todo Rⁿ."),
                "Existe inversa izquierda C con CA=I: "
                + estado_si_no(datos["inversa_izquierda"]),
                "Existe inversa derecha D con AD=I: "
                + estado_si_no(datos["inversa_derecha"]),
            ])
            if datos["inversa"] is not None:
                lineas.append("\nCálculo de A⁻¹ por Gauss-Jordan:")
                for indice, (descripcion, estado) in enumerate(datos["pasos_inversa"], 1):
                    lineas.extend([
                        f"Paso {indice}: {descripcion}", formatear_matriz(estado)
                    ])
                lineas.extend([
                    "A⁻¹ =", formatear_matriz(datos["inversa"]),
                    "A·A⁻¹ =", formatear_matriz(datos["producto_a_inversa"]),
                    "A⁻¹·A =", formatear_matriz(datos["producto_inversa_a"]),
                    "Ambas verificaciones dan I: "
                    + ("Sí" if datos["inversa_izquierda"] and datos["inversa_derecha"] else "No"),
                ])
            lineas.extend([
                "\nConclusión: A "
                + ("es invertible; los criterios equivalentes se cumplen."
                   if datos["invertible"]
                   else "es singular; falla al menos uno de los criterios de invertibilidad."),
            ])
            reemplazar_texto(
                self.resultado,
                "\n".join(lineas),
                "A es invertible" if datos["invertible"] else "A es singular",
            )
            matrices_vista = [("Matriz A", A), ("Forma escalonada", datos["matriz_escalonada"])]
            matrices_vista.extend(
                (f"Estado del determinante, paso {indice}", estado)
                for indice, (_, estado) in enumerate(datos["pasos_determinante"], 1)
            )
            matrices_vista.extend(
                (f"Reducción de [A | 0], paso {indice}", paso["matriz"])
                for indice, paso in enumerate(datos["pasos_eliminacion"], 1)
            )
            vectores_vista = []
            if datos["inversa"] is not None:
                matrices_vista.extend([
                    ("Inversa A⁻¹", datos["inversa"]),
                    ("A · A⁻¹", datos["producto_a_inversa"]),
                    ("A⁻¹ · A", datos["producto_inversa_a"]),
                ])
                matrices_vista.extend(
                    (f"Gauss-Jordan, paso {indice}", estado)
                    for indice, (_, estado) in enumerate(datos["pasos_inversa"], 1)
                )
            conclusion_vista = (
                "A es invertible; los criterios equivalentes se cumplen."
                if datos["invertible"] else
                "A es singular; los criterios de invertibilidad no se cumplen."
            )
            detalle_criterios = (
                f"Dimensión: {n} × {n}; det(A) = {formatear_valor(datos['determinante'])}; "
                f"rango = {datos['rango']} de {n}; columnas pivote: {columnas_texto or 'ninguna'}.",
                f"Pivote en cada columna: {estado_si_no(datos['pivote_en_cada_columna'])}; "
                f"independencia: {estado_si_no(datos['columnas_independientes'])}; "
                f"inyectiva: {estado_si_no(datos['transformacion_inyectiva'])}; "
                f"sobreyectiva: {estado_si_no(datos['transformacion_sobreyectiva'])}.",
                f"Inversa izquierda CA = I: {estado_si_no(datos['inversa_izquierda'])}; "
                f"inversa derecha AD = I: {estado_si_no(datos['inversa_derecha'])}.",
            )
            ModuloPropiedades._actualizar_vistas_resultado(
                self, "Criterios equivalentes de invertibilidad", conclusion_vista,
                ("Invertible" if datos["invertible"] else "Singular",
                 "success" if datos["invertible"] else "warning"),
                matrices_vista, vectores_vista, "\n".join(lineas), detalle_criterios,
            )
        except (ValueError, ZeroDivisionError) as error:
            mensaje_error(error)
            ModuloPropiedades._mostrar_error_propiedades(self, error)

    @staticmethod
    def _crear_matriz(parent, filas, columnas):
        """Crea una cuadrícula de entradas para una matriz."""
        tabla = ctk.CTkFrame(parent, fg_color="transparent")
        tabla.pack(anchor="w")
        entradas = []
        for i in range(filas):
            fila = []
            for j in range(columnas):
                celda = entrada_numero(tabla)
                celda.grid(row=i, column=j, padx=3, pady=3)
                fila.append(celda)
            entradas.append(fila)
        return entradas

    @staticmethod
    def _leer_matriz_transposicion(entradas, nombre):
        return [
            [leer_fraccion(celda, f"Una entrada de {nombre}") for celda in fila]
            for fila in entradas
        ]

    def _crear_vector(self, parent, fila, nombre, columnas):
        """Crea una fila con el nombre y n entradas: un vector de R^n."""
        etiqueta(parent, nombre, tamano=14, color="texto", negrita=True).grid(
            row=fila, column=0, sticky="w", padx=(10, 12), pady=3
        )
        entradas = []
        for j in range(columnas):
            celda = entrada_numero(parent)
            celda.grid(row=fila, column=j + 1, padx=3, pady=3)
            entradas.append(celda)
        return entradas

    def actualizar_entradas(self):
        """Reconstruye la matriz A y los vectores con las dimensiones indicadas."""
        self._ocultar_vistas_resultado()
        try:
            m = leer_entero(self.entry_m, "Las filas de A")
            n = leer_entero(self.entry_n, "Las columnas de A")
        except ValueError as error:
            mensaje_error(error)
            return
        for widget in self.panel_entradas.winfo_children():
            widget.destroy()

        subtitulo(self.panel_entradas, f"Matriz A  ({m} × {n})").pack(
            anchor="w", padx=10, pady=(20, 6)
        )
        marco_matriz = ctk.CTkFrame(self.panel_entradas, fg_color="transparent")
        marco_matriz.pack(anchor="w", padx=6)
        self.entradas_A = []
        for i in range(m):
            fila = []
            for j in range(n):
                celda = entrada_numero(marco_matriz)
                celda.grid(row=i, column=j, padx=3, pady=3)
                fila.append(celda)
            self.entradas_A.append(fila)

        subtitulo(self.panel_entradas, "Vectores u y v").pack(
            anchor="w", padx=10, pady=(20, 6)
        )
        marco_vectores = ctk.CTkFrame(self.panel_entradas, fg_color="transparent")
        marco_vectores.pack(anchor="w")
        self.entradas_u = self._crear_vector(marco_vectores, 0, "u", n)
        self.entradas_v = self._crear_vector(marco_vectores, 1, "v", n)
        reemplazar_texto(self.resultado, "")
        self._ajustar_altura_pestanas_entrada()

    def _ajustar_altura_pestanas_entrada(self):
        """Deja que el contenedor exterior desplace tablas de hasta 12 filas."""
        if not hasattr(self, "pestanas_entrada"):
            return
        filas_linealidad = len(self.entradas_A)
        filas_transposicion = max(
            len(self.entradas_A_transposicion), len(self.entradas_B_transposicion)
        )
        filas_producto = sum(len(matriz) for matriz in self.entradas_producto.values())
        filas_criterios = len(self.entradas_invertibilidad)
        alturas = (
            360 + 44 * filas_linealidad,
            460 + 44 * filas_producto,
            520 + 44 * filas_transposicion,
            260 + 44 * filas_criterios,
        )
        self.pestanas_entrada.configure(height=max(alturas))

    def _leer_vector(self, entradas, nombre):
        """Convierte un conjunto de celdas a un vector de Fraction."""
        return [leer_fraccion(celda, nombre) for celda in entradas]

    def verificar(self):
        """Calcula y presenta las dos igualdades mediante pasos agrupados."""
        try:
            A = [
                [leer_fraccion(celda, "Una entrada de A") for celda in fila]
                for fila in self.entradas_A
            ]
            u = self._leer_vector(self.entradas_u, "u")
            v = self._leer_vector(self.entradas_v, "v")
            c = leer_fraccion(self.entry_c, "El escalar c")
            datos = verificar_propiedades(A, u, v, c)

            def vector(clave):
                """Escribe como (a, b, …) el vector guardado con esa clave."""
                return formatear_vector(datos[clave])

            estado_a = "SE CUMPLE" if datos["a_se_cumple"] else "NO SE CUMPLE"
            estado_b = "SE CUMPLE" if datos["b_se_cumple"] else "NO SE CUMPLE"
            u_mas_v = datos["a_u_mas_v"]
            au = datos["a_Au"]
            av = datos["a_Av"]
            au_mas_av = datos["a_Au_mas_Av"]
            cu = datos["b_c_por_u"]
            c_au = datos["b_c_por_Au"]
            texto = (
                "MÓDULO 7: PROPIEDADES DEL PRODUCTO MATRIZ-VECTOR\n"
                f"A es de dimensión {len(A)}×{len(A[0])}; u y v tienen "
                f"dimensión {len(u)} y sus imágenes tienen dimensión {len(A)}.\n"
                f"A =\n{formatear_matriz(A)}\n"
                f"u = {formatear_vector(u)};  v = {formatear_vector(v)};  "
                f"c = {formatear_valor(c)}\n\n"
                "A) A(u+v) = Au+Av\n"
                "  La aditividad afirma que aplicar A a la suma equivale a "
                "sumar las imágenes. Es válida porque cada componente de Ax "
                "es una suma de productos y la suma distribuye sobre sus términos. "
                "Comprobamos esta igualdad para los datos ingresados.\n"
                "  1. Sumamos u y v componente a componente:\n"
                f"{_explicar_suma_vectores(u, v, u_mas_v)}\n"
                f"     u+v = {vector('a_u_mas_v')}\n"
                "  2. Lado izquierdo: multiplicamos cada fila de A por u+v.\n"
                f"{_explicar_producto_matriz_vector(A, u_mas_v, datos['a_A_por_u_mas_v'], 'A(u+v)')}\n"
                f"     A(u+v) = {vector('a_A_por_u_mas_v')}\n"
                "  3. Calculamos por separado Au y Av:\n"
                f"{_explicar_producto_matriz_vector(A, u, au, 'Au')}\n"
                f"     Au = {vector('a_Au')}\n"
                f"{_explicar_producto_matriz_vector(A, v, av, 'Av')}\n"
                f"     Av = {vector('a_Av')}\n"
                "  4. Lado derecho: sumamos Au y Av componente a componente:\n"
                f"{_explicar_suma_vectores(au, av, au_mas_av)}\n"
                f"     Au+Av = {vector('a_Au_mas_Av')}\n"
                f"  Comparación: {vector('a_A_por_u_mas_v')} = "
                f"{vector('a_Au_mas_Av')} -> {estado_a}\n\n"
                "B) A(cu) = c(Au)\n"
                "  La homogeneidad afirma que multiplicar u por c antes de "
                "aplicar A equivale a multiplicar Au por c, ya que el escalar "
                "puede factorizarse en cada suma de productos de las filas.\n"
                "  1. Multiplicamos cada componente de u por c:\n"
                f"{_explicar_escalado(c, u, cu)}\n"
                f"     cu = {vector('b_c_por_u')}\n"
                "  2. Lado izquierdo: aplicamos A a cu:\n"
                f"{_explicar_producto_matriz_vector(A, cu, datos['b_A_por_cu'], 'A(cu)')}\n"
                f"     A(cu) = {vector('b_A_por_cu')}\n"
                f"  3. Au = {vector('b_Au')}\n"
                "  4. Lado derecho: multiplicamos cada componente de Au por c:\n"
                f"{_explicar_escalado(c, au, c_au)}\n"
                f"     c(Au) = {vector('b_c_por_Au')}\n"
                f"  Comparación: {vector('b_A_por_cu')} = "
                f"{vector('b_c_por_Au')} -> {estado_b}\n\n"
                "La coincidencia confirma las igualdades para estos valores; "
                "esta comprobación numérica no sustituye una demostración "
                "para todos los vectores y escalares.\n"
            )
            resumen = (
                f"A(u + v) = Au + Av:  {estado_a.lower()}    ·    "
                f"A(cu) = c(Au):  {estado_b.lower()}"
            )
            reemplazar_texto(self.resultado, texto, resumen)
            conclusion_vista = (
                "Aditividad y homogeneidad verificadas para los datos ingresados."
                if datos["a_se_cumple"] and datos["b_se_cumple"]
                else "Una o ambas comprobaciones no coinciden para los datos ingresados."
            )
            ModuloPropiedades._actualizar_vistas_resultado(
                self, "Linealidad del producto matriz-vector", conclusion_vista,
                ("Propiedades verificadas" if datos["a_se_cumple"] and datos["b_se_cumple"]
                 else "Comprobación no satisfecha", "success" if datos["a_se_cumple"] and datos["b_se_cumple"] else "warning"),
                [("Matriz A", A)],
                [("u", u), ("v", v)] + [(nombre, datos[clave]) for nombre, clave in (
                    ("u + v", "a_u_mas_v"),
                    ("Au", "a_Au"), ("Av", "a_Av"),
                    ("A(u + v)", "a_A_por_u_mas_v"),
                    ("Au + Av", "a_Au_mas_Av"), ("cu", "b_c_por_u"),
                    ("A(cu)", "b_A_por_cu"), ("c(Au)", "b_c_por_Au"),
                )],
                texto,
                (f"Dimensión de A: {len(A)} × {len(A[0])}; u, v ∈ R^{len(u)}; c = {formatear_valor(c)}",),
            )
        except (ValueError, ZeroDivisionError) as error:
            mensaje_error(error)
            ModuloPropiedades._mostrar_error_propiedades(self, error)

    def verificar_transposicion(self):
        """Calcula y compara los dos lados del teorema seleccionado."""
        try:
            teorema = self.teorema_transposicion_var.get()
            A = self._leer_matriz_transposicion(self.entradas_A_transposicion, "A")
            B = None
            if teorema in (TEOREMAS_TRANSPOSICION[1], TEOREMAS_TRANSPOSICION[3], TEOREMAS_TRANSPOSICION[4]):
                B = self._leer_matriz_transposicion(self.entradas_B_transposicion, "B")
            c = None
            if teorema in (TEOREMAS_TRANSPOSICION[2], TEOREMAS_TRANSPOSICION[4]):
                c = leer_fraccion(self.entries_dim_transposicion["at_c"], "El escalar c (r)")
            pasos, nombre_izq, lado_izq, nombre_der, lado_der, coincide = (
                calcular_teorema_transposicion(teorema, A, B, c)
            )
            def actualizar_vistas(procedimiento):
                matrices_vista = [("Matriz A", A)]
                if B is not None:
                    matrices_vista.append(("Matriz B", B))
                matrices_vista.extend((nombre, matriz) for nombre, matriz in pasos if matriz is not None)
                for nombre, matriz in ((nombre_izq, lado_izq), (nombre_der, lado_der)):
                    if isinstance(matriz, list) and nombre not in {n for n, _ in matrices_vista}:
                        matrices_vista.append((nombre, matriz))
                detalles = [f"Dimensión de A: {len(A)} × {len(A[0])}."]
                if B is not None:
                    detalles.append(f"Dimensión de B: {len(B)} × {len(B[0])}.")
                if c is not None:
                    detalles.append(f"Escalar c = {formatear_valor(c)}.")
                ModuloPropiedades._actualizar_vistas_resultado(
                    self, teorema, f"{nombre_izq} = {nombre_der}: "
                    f"{'se cumple' if coincide else 'no se cumple'}",
                    ("Igualdad verificada" if coincide else "Comprobación no satisfecha",
                     "success" if coincide else "warning"),
                    matrices_vista, [], procedimiento, detalles,
                    [("Matriz A", A)] + ([ ("Matriz B", B) ] if B is not None else [])
                    + ([(nombre_izq, lado_izq)] if isinstance(lado_izq, list) else [])
                    + ([(nombre_der, lado_der)] if isinstance(lado_der, list) else []),
                )
            if teorema == TEOREMAS_TRANSPOSICION[1]:
                texto = "\n".join([
                    f"Verificación: {teorema}",
                    f"Matriz A ({len(A)}×{len(A[0])}) =",
                    formatear_matriz(A),
                    f"Matriz B ({len(B)}×{len(B[0])}) =",
                    formatear_matriz(B),
                    _explicar_transposicion_suma(
                        A, B, pasos, lado_izq, lado_der, coincide
                    ),
                ])
                reemplazar_texto(
                    self.resultado,
                    texto,
                    f"{nombre_izq} = {nombre_der}: "
                    f"{'se cumple' if coincide else 'no se cumple'}",
                )
                actualizar_vistas(texto)
                return
            if teorema == TEOREMAS_TRANSPOSICION[3]:
                texto = "\n".join([
                    f"Verificación: {teorema}",
                    f"Matriz A ({len(A)}×{len(A[0])}) =",
                    formatear_matriz(A),
                    f"Matriz B ({len(B)}×{len(B[0])}) =",
                    formatear_matriz(B),
                    _explicar_transposicion_producto(
                        A, B, pasos, lado_izq, lado_der, coincide
                    ),
                ])
                reemplazar_texto(
                    self.resultado,
                    texto,
                    f"{nombre_izq} = {nombre_der}: "
                    f"{'se cumple' if coincide else 'no se cumple'}",
                )
                actualizar_vistas(texto)
                return
            lineas = [f"Verificación: {teorema}", "Matriz A:", formatear_matriz(A)]
            if B is not None:
                lineas.extend(["Matriz B:", formatear_matriz(B)])
            if c is not None:
                lineas.append(f"Escalar c = {formatear_valor(c)}")
            lineas.append("Operaciones intermedias:")
            for descripcion, matriz in pasos:
                lineas.extend([f"{descripcion} =", formatear_matriz(matriz), ""])
            lineas.extend([
                f"Lado izquierdo: {nombre_izq} =", formatear_matriz(lado_izq),
                f"Lado derecho: {nombre_der} =", formatear_matriz(lado_der),
                "Coinciden: " + ("SÍ" if coincide else "NO"),
            ])
            reemplazar_texto(
                self.resultado,
                "\n".join(lineas),
                f"{nombre_izq} = {nombre_der}: {'se cumple' if coincide else 'no se cumple'}",
            )
            actualizar_vistas("\n".join(lineas))
        except (ValueError, ZeroDivisionError) as error:
            mensaje_error(error)
            ModuloPropiedades._mostrar_error_propiedades(self, error)

    def verificar_inversa_determinante(self):
        """Calcula los dos lados y presenta las trazas del teorema elegido."""
        try:
            teorema = self.teorema_inversa_determinante_var.get()
            A = self._leer_matriz_transposicion(self.entradas_A_transposicion, "A")
            B = None
            if teorema in (
                TEOREMAS_INVERSA_DETERMINANTE[1],
                TEOREMAS_INVERSA_DETERMINANTE[4],
            ):
                B = self._leer_matriz_transposicion(self.entradas_B_transposicion, "B")
            pasos, nombre_izq, lado_izq, nombre_der, lado_der, coincide = (
                calcular_teorema_inversa_determinante(teorema, A, B)
            )
            matrices_vista = [("Matriz A", A)]
            if B is not None:
                matrices_vista.append(("Matriz B", B))
            matrices_vista.extend(
                (descripcion, estado) for descripcion, estado in pasos
                if isinstance(estado, list)
            )
            for nombre, valor in ((nombre_izq, lado_izq), (nombre_der, lado_der)):
                if isinstance(valor, list) and nombre not in {n for n, _ in matrices_vista}:
                    matrices_vista.append((nombre, valor))
            detalle = [f"Dimensión de A: {len(A)} × {len(A[0])}."]
            if B is not None:
                detalle.append(f"Dimensión de B: {len(B)} × {len(B[0])}.")
            for nombre, valor in ((nombre_izq, lado_izq), (nombre_der, lado_der)):
                if not isinstance(valor, list):
                    detalle.append(f"{nombre} = {formatear_valor(valor)}.")
            lineas = [f"Verificación: {teorema}", "Matriz A:", formatear_matriz(A)]
            if B is not None:
                lineas.extend(["Matriz B:", formatear_matriz(B)])
            lineas.append("Operaciones intermedias:")
            for descripcion, estado in pasos:
                lineas.append(descripcion)
                if estado is not None:
                    lineas.append(formatear_matriz(estado))
                lineas.append("")
            formato_lado = lambda valor: (
                formatear_matriz(valor) if isinstance(valor, list)
                else formatear_valor(valor)
            )
            lineas.extend([
                f"Lado izquierdo: {nombre_izq} =", formato_lado(lado_izq),
                f"Lado derecho: {nombre_der} =", formato_lado(lado_der),
                "Coinciden: " + ("SÍ" if coincide else "NO"),
            ])
            reemplazar_texto(
                self.resultado,
                "\n".join(lineas),
                f"{nombre_izq} = {nombre_der}: {'se cumple' if coincide else 'no se cumple'}",
            )
            ModuloPropiedades._actualizar_vistas_resultado(
                self, teorema,
                f"{nombre_izq} = {nombre_der}: {'se cumple' if coincide else 'no se cumple'}",
                ("Igualdad verificada" if coincide else "Comprobación no satisfecha",
                 "success" if coincide else "warning"),
                matrices_vista, [], "\n".join(lineas), detalle,
                [("Matriz A", A)] + ([ ("Matriz B", B) ] if B is not None else [])
                + ([(nombre_izq, lado_izq)] if isinstance(lado_izq, list) else [])
                + ([(nombre_der, lado_der)] if isinstance(lado_der, list) else []),
            )
        except (ValueError, ZeroDivisionError) as error:
            mensaje_error(error)
            ModuloPropiedades._mostrar_error_propiedades(self, error)

    def cargar_ejemplo(self):
        """Carga A, u, v y c y verifica A(u + v) = Au + Av y A(cu) = c(Au)."""
        llenar([self.entry_m, self.entry_n, self.entry_c], [2, 2, 3])
        self.actualizar_entradas()
        for fila, valores in zip(self.entradas_A, [[1, 2], [3, 4]]):
            llenar(fila, valores)
        llenar(self.entradas_u, [1, 0])
        llenar(self.entradas_v, [0, 1])
        self.verificar()

    def limpiar(self):
        """Restablece entradas, dimensiones, selectores y resultados del módulo."""
        self._ocultar_vistas_resultado()

        grupos_matrices = (
            self.entradas_A,
            self.entradas_u,
            self.entradas_v,
            self.entradas_A_transposicion,
            self.entradas_B_transposicion,
            *self.entradas_producto.values(),
            self.entradas_invertibilidad,
        )
        reiniciar_celdas(*grupos_matrices)

        campos = (
            self.entry_m,
            self.entry_n,
            *self.entries_dim_transposicion.values(),
            *self.entries_dim_producto.values(),
            self.entry_orden_invertibilidad,
            self.entry_c,
        )
        for entrada in campos:
            entrada.delete(0, "end")
            entrada.insert(0, "2")

        self.teorema_transposicion_var.set(TEOREMAS_TRANSPOSICION[0])
        self.teorema_inversa_determinante_var.set(TEOREMAS_INVERSA_DETERMINANTE[0])
        self.teorema_producto_var.set(TEOREMAS_PRODUCTO[0])
        self.pestanas_entrada.set("Linealidad")
        self.pestanas_resultado.set("Resumen")

        # Reconstruye solo las tablas dinámicas para que sus dimensiones
        # coincidan con los campos restablecidos y todas queden en cero.
        self.actualizar_entradas()
        self._actualizar_matrices_transposicion()
        self._actualizar_matrices_producto()
        self._actualizar_matriz_invertibilidad()
        reemplazar_texto(self.resultado, "")
