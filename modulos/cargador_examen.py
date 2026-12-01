"""
Carga los datos de un ejercicio de la guía del examen en las casillas de su módulo.

Solo llena las casillas y deja elegidas las opciones; NO pulsa el botón de resolver
(eso lo hace la persona, como pide el examen). Los datos vienen de backend/ejercicios_examen.py.
Autores: Grupo 6 (Franklin Callejas, Daniella Rocha, Elías Flores, Daris Mayorga, Yaritza Reyes).
"""

from modulos._comun import llenar, reemplazar_texto


def _llenar_matriz(celdas, valores):
    for fila, fila_valores in zip(celdas, valores):
        llenar(fila, fila_valores)


def _sistema(panel, c):
    llenar([panel.entry_m, panel.entry_n], [len(c["A"]), len(c["A"][0])])
    panel.actualizar_entradas()
    _llenar_matriz(panel.entradas_A, c["A"])
    llenar(panel.entradas_b, c["b"])
    panel.metodo.set(c["metodo"])


def _matrices(panel, c):
    A, B = c["A"], c["B"] or [[0] * len(c["A"][0]) for _ in c["A"]]
    llenar([panel.entries_dim[k] for k in ("am", "an", "bm", "bn")], [len(A), len(A[0]), len(B), len(B[0])])
    panel.actualizar_entradas()
    _llenar_matriz(panel.entradas_A, A)
    _llenar_matriz(panel.entradas_B, B)
    if c["C"]:
        _llenar_matriz(panel.entradas_C, c["C"])
    if c["k"] is not None:
        llenar([panel.entry_escalar], [c["k"]])


def _determinante(panel, c):
    llenar([panel.entry_n], [len(c["A"])])
    panel.actualizar_entradas()
    _llenar_matriz(panel.entradas, c["A"])


def _lu(panel, c):
    from modulos.modulo_lu import SIN_PIVOTEO
    llenar([panel.entry_m, panel.entry_n], [len(c["A"]), len(c["A"][0])])
    panel.actualizar_entradas()
    _llenar_matriz(panel.entradas_A, c["A"])
    llenar(panel.entradas_b, c["b"])
    panel.selector_pivoteo.set(SIN_PIVOTEO)


def _independencia(panel, c):
    vectores = c["vectores"]
    llenar([panel.entry_k, panel.entry_n], [len(vectores), len(vectores[0])])
    panel.actualizar_entradas()
    for columna, valores in zip(panel.entradas_vectores, vectores):
        llenar(columna, valores)


def _combinacion(panel, c):
    vectores = c["vectores"]
    llenar([panel.entry_n, panel.entry_k], [len(c["b"]), len(vectores)])
    panel.actualizar_entradas()
    for columna, valores in zip(panel.vectores_entries, vectores):
        llenar(columna, valores)
    llenar(panel.b_entries, c["b"])


def _vectores_op(panel, c):
    llenar([panel.entry_n, panel.entry_k], [len(c["u"]), 2])
    panel.actualizar_entradas()
    llenar(panel.vectores_entries[0], c["u"])
    llenar(panel.vectores_entries[1], c["v"])


def _linealidad(panel, c):
    panel.pestanas_entrada.set("Linealidad")
    llenar([panel.entry_m, panel.entry_n, panel.entry_c], [len(c["A"]), len(c["A"][0]), c["c"]])
    panel.actualizar_entradas()
    _llenar_matriz(panel.entradas_A, c["A"])
    llenar(panel.entradas_u, c["u"])
    llenar(panel.entradas_v, c["v"])


def _matrices_transposicion(panel, c):
    panel.pestanas_entrada.set("Transposición")
    A, B = c["A"], c["B"]
    dims = panel.entries_dim_transposicion
    llenar([dims["at_m"], dims["at_n"], dims["bt_m"], dims["bt_n"]], [len(A), len(A[0]), len(B), len(B[0])])
    panel._actualizar_matrices_transposicion()
    _llenar_matriz(panel.entradas_A_transposicion, A)
    _llenar_matriz(panel.entradas_B_transposicion, B)


def _transposicion(panel, c):
    _matrices_transposicion(panel, c)
    panel.teorema_transposicion_var.set(c["teorema"])
    llenar([panel.entries_dim_transposicion["at_c"]], [c["c"]])


def _inv_det(panel, c):
    _matrices_transposicion(panel, c)
    panel.teorema_inversa_determinante_var.set(c["teorema"])


def _biseccion(panel, c):
    from modulos.modulo_metodos_numericos import CRITERIO_EXAMEN_BISECCION
    panel.pestanas.set("Bisección")
    llenar([panel.b_expr, panel.b_a, panel.b_b, panel.b_tol, panel.b_max], [c["f"], c["a"], c["b"], c["tol"], c["max"]])
    panel.b_criterio.set(CRITERIO_EXAMEN_BISECCION)


def _newton(panel, c):
    panel.pestanas.set("Newton-Raphson")
    llenar([panel.nr_expr, panel.nr_x0, panel.nr_tol, panel.nr_max], [c["f"], c["x0"], c["tol"], c["max"]])


def _binario(panel, c):
    panel.pestanas.set("Notación posicional")
    llenar([panel.n_binario], [c["valor"]])


def _decimal(panel, c):
    panel.pestanas.set("Notación posicional")
    llenar([panel.n_decimal], [c["valor"]])


def _errores(panel, c):
    panel.pestanas.set("Errores numéricos")
    llenar([panel.e_verdadero, panel.e_aproximado], [c["verdadero"], c["aproximado"]])


def _propagacion(panel, c):
    panel.pestanas.set("Errores numéricos")
    llenar([panel.e_f, panel.e_x, panel.e_dx], [c["f"], c["x"], c["dx"]])


def _serie(panel, c):
    panel.pestanas.set("Errores numéricos")
    llenar([panel.s_x, panel.s_tol, panel.s_verdadero], [c["x"], c["tol"], c["verdadero"]])


def _iterativo(panel, c):
    from modulos.modulo_iterativos import CRITERIO_EXAMEN, NO_REORDENAR
    llenar([panel.entry_n, panel.entry_tol, panel.entry_max], [len(c["A"]), c["tol"], 100])
    panel.actualizar_entradas()
    _llenar_matriz(panel.entradas_A, c["A"])
    llenar(panel.entradas_b, c["b"])
    llenar(panel.entradas_x0, [0] * len(c["A"]))
    # La guía ya da sistemas dominantes: no se reordena para que la tabla coincida con la del papel.
    panel.selector.set(NO_REORDENAR)
    panel.selector_criterio.set(CRITERIO_EXAMEN)


CARGADORES = {
    "sistema": _sistema, "matrices": _matrices, "determinante": _determinante, "lu": _lu,
    "independencia": _independencia, "combinacion": _combinacion, "vectores_op": _vectores_op,
    "linealidad": _linealidad, "transposicion": _transposicion, "inv_det": _inv_det,
    "biseccion": _biseccion, "newton": _newton, "binario": _binario, "decimal": _decimal,
    "errores": _errores, "propagacion": _propagacion, "serie": _serie, "iterativo": _iterativo,
}


def cargar(app, modulo, carga):
    """Abre el módulo y llena sus casillas con la carga indicada (sin resolver)."""
    app.mostrar_modulo(modulo)
    panel = app.paneles[modulo]
    CARGADORES[carga["tipo"]](panel, carga)
    resultado = getattr(panel, "resultado", None)
    # Se limpia el resultado anterior para que no se confunda con el ejercicio nuevo.
    if resultado is not None and hasattr(resultado, "respuesta"):
        reemplazar_texto(resultado, "")
    return panel
