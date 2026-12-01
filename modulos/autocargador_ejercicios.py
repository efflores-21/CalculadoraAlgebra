"""Auto-rellenado de widgets en cada módulo según el número de ejercicio (1–131)."""

from __future__ import annotations
from backend.datos_ejercicios import DATOS_EJERCICIOS


def _set_entry(widget, valor) -> None:
    if widget is None or valor is None:
        return
    try:
        widget.delete(0, "end")
        widget.insert(0, str(valor))
    except Exception:
        pass


def _llenar_matriz(entradas_2d, matriz) -> None:
    if not entradas_2d or not matriz:
        return
    for i, fila in enumerate(matriz):
        if i >= len(entradas_2d):
            break
        for j, val in enumerate(fila):
            if j < len(entradas_2d[i]):
                _set_entry(entradas_2d[i][j], val)


def _llenar_vector(entradas_1d, vector) -> None:
    if not entradas_1d or not vector:
        return
    for i, val in enumerate(vector):
        if i < len(entradas_1d):
            _set_entry(entradas_1d[i], val)


def _llamar_primero(obj, nombres: tuple[str, ...], *args):
    for nombre in nombres:
        fn = getattr(obj, nombre, None)
        if callable(fn):
            return fn(*args)
    return None


def _seleccionar_en_widget(widget, texto_objetivo: str) -> None:
    if widget is None or not texto_objetivo:
        return
    try:
        valores = getattr(widget, "_values", None) or getattr(widget, "cget", lambda _: [])("values")
        for v in valores:
            if texto_objetivo.lower() in str(v).lower():
                widget.set(v)
                cmd = getattr(widget, "_command", None)
                if callable(cmd):
                    cmd(v)
                return
        widget.set(texto_objetivo)
    except Exception:
        pass


def _seleccionar_tab(modulo, nombre_tab: str) -> None:
    for attr in ("tabs", "tabview", "pestanas", "selector_pestana", "notebook"):
        tv = getattr(modulo, attr, None)
        if tv is None:
            continue
        try:
            nombres = getattr(tv, "_name_list", [])
            for n in nombres:
                if nombre_tab.lower() in n.lower():
                    tv.set(n)
                    return
            tv.set(nombre_tab)
            return
        except Exception:
            pass


# ── Cargadores específicos por módulo ──────────────────────────────────────

def _cargar_sistemas(mod, d: dict) -> None:
    A, b = d.get("A"), d.get("b")
    if A:
        _set_entry(getattr(mod, "entry_m", None), len(A))
        _set_entry(getattr(mod, "entry_n", None), len(A[0]))
        _llamar_primero(mod, ("actualizar_entradas", "crear_entradas", "generar_tabla"))
        _llenar_matriz(getattr(mod, "entradas_A", None), A)
    if b:
        _llenar_vector(getattr(mod, "entradas_b", None), b)
    if d.get("metodo"):
        sel = getattr(mod, "metodo", None) or getattr(mod, "selector_metodo", None)
        _seleccionar_en_widget(sel, d["metodo"])


def _cargar_matrices(mod, d: dict) -> None:
    A, B = d.get("A"), d.get("B")
    dims = getattr(mod, "entries_dim", None)
    if isinstance(dims, dict):
        if A:
            for k_f, k_c in (("A", None), ("filas_A", "cols_A"), ("mA", "nA")):
                if k_f in dims and isinstance(dims[k_f], (tuple, list)):
                    _set_entry(dims[k_f][0], len(A))
                    _set_entry(dims[k_f][1], len(A[0]))
                elif k_f in dims and k_c in dims:
                    _set_entry(dims[k_f], len(A))
                    _set_entry(dims[k_c], len(A[0]))
        if B:
            for k_f, k_c in (("B", None), ("filas_B", "cols_B"), ("mB", "nB")):
                if k_f in dims and isinstance(dims[k_f], (tuple, list)):
                    _set_entry(dims[k_f][0], len(B))
                    _set_entry(dims[k_f][1], len(B[0]))
                elif k_f in dims and k_c in dims:
                    _set_entry(dims[k_f], len(B))
                    _set_entry(dims[k_c], len(B[0]))
    _llamar_primero(mod, ("actualizar_entradas", "crear_entradas", "construir_matrices"))
    if A:
        _llenar_matriz(getattr(mod, "entradas_A", None), A)
    if B:
        _llenar_matriz(getattr(mod, "entradas_B", None), B)
    if d.get("escalar") is not None:
        _set_entry(getattr(mod, "entry_escalar", None), d["escalar"])


def _cargar_determinantes(mod, d: dict) -> None:
    A = d.get("A")
    if A:
        _set_entry(getattr(mod, "entry_n", None), len(A))
        _llamar_primero(mod, ("actualizar_entradas", "crear_entradas", "generar_matriz"))
        _llenar_matriz(getattr(mod, "entradas", None) or getattr(mod, "entradas_A", None), A)


def _cargar_lu(mod, d: dict) -> None:
    A, b = d.get("A"), d.get("b")
    if A:
        _set_entry(getattr(mod, "entry_m", None), len(A))
        _set_entry(getattr(mod, "entry_n", None), len(A[0]))
        _llamar_primero(mod, ("actualizar_entradas", "crear_entradas"))
        _llenar_matriz(getattr(mod, "entradas_A", None), A)
    if b:
        _llenar_vector(getattr(mod, "entradas_b", None), b)
    sel = getattr(mod, "selector_pivoteo", None)
    if sel is not None and "pivoteo" in d:
        _seleccionar_en_widget(sel, "Pivoteo" if d["pivoteo"] else "Sin pivoteo")


def _cargar_iterativos(mod, d: dict) -> None:
    A, b, x0 = d.get("A"), d.get("b"), d.get("x0")
    if A:
        _set_entry(getattr(mod, "entry_n", None), len(A))
        _llamar_primero(mod, ("actualizar_entradas", "crear_entradas"))
        _llenar_matriz(getattr(mod, "entradas_A", None), A)
    if b:
        _llenar_vector(getattr(mod, "entradas_b", None), b)
    if x0:
        _llenar_vector(getattr(mod, "entradas_x0", None), x0)
    _set_entry(getattr(mod, "entry_tol", None), d.get("tol"))
    _set_entry(getattr(mod, "entry_max", None), d.get("max_iter"))
    sel = getattr(mod, "selector", None)
    if sel is not None:
        _seleccionar_en_widget(sel, "No reordenar")


def _cargar_operaciones_vectores(mod, d: dict) -> None:
    vecs = d.get("vectores", [])
    if vecs:
        _set_entry(getattr(mod, "entry_k", None), len(vecs))
        _set_entry(getattr(mod, "entry_n", None), len(vecs[0]))
        _llamar_primero(mod, ("actualizar_entradas", "crear_entradas", "generar_vectores"))
        grid = getattr(mod, "vectores_entries", None)
        if grid:
            # Soporta tanto [k][n] (por vector) como [n][k] (por componente)
            if len(grid) == len(vecs) and len(grid[0]) == len(vecs[0]):
                _llenar_matriz(grid, vecs)
            elif len(grid) == len(vecs[0]) and len(grid[0]) == len(vecs):
                for j, vec in enumerate(vecs):
                    for i, val in enumerate(vec):
                        _set_entry(grid[i][j], val)
    if d.get("b"):
        _llenar_vector(getattr(mod, "b_entries", None), d["b"])
    if d.get("escalar") is not None:
        _set_entry(getattr(mod, "entry_c", None), d["escalar"])


def _cargar_vectores(mod, d: dict) -> None:
    vecs = d.get("vectores", [])
    if vecs:
        _set_entry(getattr(mod, "entry_k", None), len(vecs))
        _set_entry(getattr(mod, "entry_n", None), len(vecs[0]))
        _llamar_primero(mod, ("actualizar_entradas", "crear_entradas", "generar_entradas"))
        grid = getattr(mod, "entradas_vectores", None)
        if grid:
            if len(grid) == len(vecs) and len(grid[0]) == len(vecs[0]):
                _llenar_matriz(grid, vecs)
            elif len(grid) == len(vecs[0]) and len(grid[0]) == len(vecs):
                for j, vec in enumerate(vecs):
                    for i, val in enumerate(vec):
                        _set_entry(grid[i][j], val)


def _cargar_propiedades(mod, d: dict) -> None:
    if d.get("pestana"):
        _seleccionar_tab(mod, d["pestana"])
    A, B, u, v = d.get("A"), d.get("B"), d.get("u"), d.get("v")
    if d.get("pestana") == "Linealidad" and A:
        _set_entry(getattr(mod, "lin_m", None) or getattr(mod, "entry_m", None), len(A))
        _set_entry(getattr(mod, "lin_n", None) or getattr(mod, "entry_n", None), len(A[0]))
        _llamar_primero(mod, ("_crear_entradas_linealidad", "actualizar_linealidad", "actualizar_entradas"))
        _llenar_matriz(getattr(mod, "entradas_A_lin", None) or getattr(mod, "entradas_A", None), A)
        _llenar_vector(getattr(mod, "entradas_u", None), u)
        _llenar_vector(getattr(mod, "entradas_v", None), v)
    elif A and B:
        _set_entry(getattr(mod, "trans_n", None) or getattr(mod, "entry_n_trans", None), len(A))
        _llamar_primero(mod, ("_crear_entradas_transposicion", "actualizar_transposicion"))
        _llenar_matriz(getattr(mod, "entradas_A_trans", None) or getattr(mod, "entradas_A", None), A)
        _llenar_matriz(getattr(mod, "entradas_B_trans", None) or getattr(mod, "entradas_B", None), B)


def _cargar_metodos_numericos(mod, d: dict) -> None:
    pestana = d.get("pestana", "")
    if pestana:
        _seleccionar_tab(mod, pestana)

    if "Bisección" in pestana:
        _set_entry(getattr(mod, "bis_funcion", None) or getattr(mod, "entry_fx", None), d.get("funcion"))
        _set_entry(getattr(mod, "bis_a", None) or getattr(mod, "entry_a", None), d.get("a"))
        _set_entry(getattr(mod, "bis_b", None) or getattr(mod, "entry_b", None), d.get("b"))
        _set_entry(getattr(mod, "bis_tol", None) or getattr(mod, "entry_tol", None), d.get("tol"))
        _set_entry(getattr(mod, "bis_max", None) or getattr(mod, "entry_max", None), d.get("max_iter"))

    elif "Newton" in pestana:
        _set_entry(getattr(mod, "nr_funcion", None) or getattr(mod, "newton_funcion", None), d.get("funcion"))
        _set_entry(getattr(mod, "nr_x0", None) or getattr(mod, "newton_x0", None), d.get("x0"))
        _set_entry(getattr(mod, "nr_tol", None) or getattr(mod, "newton_tol", None), d.get("tol"))
        _set_entry(getattr(mod, "nr_max", None) or getattr(mod, "newton_max", None), d.get("max_iter"))

    elif "Notación" in pestana:
        _set_entry(getattr(mod, "pos_numero", None) or getattr(mod, "entry_numero", None), d.get("numero"))
        sel = getattr(mod, "pos_base", None) or getattr(mod, "selector_base", None)
        if sel is not None and d.get("base"):
            _seleccionar_en_widget(sel, d["base"])

    elif "Errores" in pestana:
        _set_entry(getattr(mod, "err_exacto", None) or getattr(mod, "entry_exacto", None), d.get("exacto"))
        _set_entry(getattr(mod, "err_aprox", None) or getattr(mod, "entry_aprox", None), d.get("aprox"))
        _set_entry(getattr(mod, "prop_funcion", None) or getattr(mod, "entry_prop_fx", None), d.get("funcion"))
        _set_entry(getattr(mod, "prop_x", None) or getattr(mod, "entry_prop_x", None), d.get("x"))
        _set_entry(getattr(mod, "prop_dx", None) or getattr(mod, "entry_prop_dx", None), d.get("dx"))


_CARGADORES = {
    "sistemas": _cargar_sistemas,
    "matrices": _cargar_matrices,
    "determinantes": _cargar_determinantes,
    "lu": _cargar_lu,
    "iterativos": _cargar_iterativos,
    "operaciones_vectores": _cargar_operaciones_vectores,
    "vectores": _cargar_vectores,
    "propiedades": _cargar_propiedades,
    "metodos_numericos": _cargar_metodos_numericos,
}


def cargar_ejercicio_en_modulo(instancia_modulo, numero: int) -> str | None:
    """Precarga el ejercicio `numero` (1–131) en la instancia del módulo abierto.
    Devuelve una nota adicional si el ejercicio tiene varios incisos o detalles manuales.
    """
    datos = DATOS_EJERCICIOS.get(int(numero))
    if not datos or instancia_modulo is None:
        return None

    cargador = _CARGADORES.get(datos["modulo"])
    if cargador:
        cargador(instancia_modulo, datos)
    return datos.get("nota")