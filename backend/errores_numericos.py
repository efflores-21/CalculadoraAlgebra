"""Cálculos de errores numéricos y ejemplos de representación en punto flotante."""

import math
import sys


def _finito(valor, nombre):
    try:
        valor = float(valor)
    except (TypeError, ValueError, OverflowError) as error:
        raise ValueError(f"{nombre} debe ser un número real finito.") from error
    if not math.isfinite(valor):
        raise ValueError(f"{nombre} debe ser un número real finito.")
    return valor


def calcular_errores(verdadero, aproximado):
    """Calcula errores absoluto, relativo y porcentual sin dividir entre cero."""
    verdadero = _finito(verdadero, "El valor verdadero")
    aproximado = _finito(aproximado, "El valor aproximado")
    absoluto = abs(verdadero - aproximado)
    if not math.isfinite(absoluto):
        raise ValueError("La diferencia entre los valores excede el rango finito de float.")
    relativo = absoluto / abs(verdadero) if verdadero != 0 else None
    return {"verdadero": verdadero, "aproximado": aproximado, "absoluto": absoluto,
            "relativo": relativo, "porcentual": relativo * 100 if relativo is not None else None}


def analizar_punto_flotante():
    """Genera ejemplos reproducibles de redondeo, épsilon, overflow y underflow."""
    suma = 0.1 + 0.2
    overflow = 1e308 * 1e308
    underflow = 1e-300 * 1e-300
    perdida = (1e16 + 1.0) - 1e16
    return {
        "suma": suma, "suma_repr": repr(suma), "igual_a_03": suma == 0.3,
        "diferencia": suma - 0.3, "epsilon": sys.float_info.epsilon,
        "epsilon_explicacion": "Distancia entre 1.0 y el siguiente float representable; no es la precisión relativa uniforme para cualquier magnitud.",
        "overflow": overflow, "overflow_es_finito": math.isfinite(overflow),
        "underflow": underflow, "perdida": perdida,
        "razon_binaria": "Algunas fracciones decimales, como 1/10, tienen expansión binaria infinita y se almacenan redondeadas.",
    }


def propagar_error(x, delta_x, expresion="sin(x) + x**2"):
    """Compara el cambio real Δf = f(x+Δx) − f(x) con la aproximación diferencial df = f'(x)·Δx.

    f(x) puede ser cualquier expresión permitida (por ejemplo x**3); su derivada se obtiene con SymPy.
    """
    # Import local: newton_raphson también usa este paquete y así se evita un ciclo de imports.
    from backend.newton_raphson import preparar_funcion

    x, delta_x = _finito(x, "x"), _finito(delta_x, "La perturbación Δx")
    x_perturbado = x + delta_x
    if not math.isfinite(x_perturbado):
        raise ValueError("x + Δx excede el rango finito de float.")
    preparada = preparar_funcion(expresion)
    funcion = preparada["funcion"]
    original, perturbado = funcion(x), funcion(x_perturbado)
    real = perturbado - original
    derivada = preparada["evaluar_derivada"](x)
    aproximado = derivada * delta_x
    if not all(math.isfinite(valor) for valor in (original, perturbado, real, derivada, aproximado)):
        raise ValueError("El cálculo de propagación excede el rango finito de float.")
    diferencia = abs(real - aproximado)
    return {"x": x, "delta_x": delta_x, "f_x": original, "f_perturbado": perturbado,
            "delta_y_real": real, "derivada": derivada, "delta_y_aproximado": aproximado,
            "diferencia_absoluta": diferencia, "expresion": preparada["expresion"],
            "derivada_simbolica": preparada["derivada"],
            "error_relativo_porcentual": diferencia / abs(real) * 100 if real != 0 else None}


def serie_maclaurin_exp(x, tolerancia_porcentual, valor_verdadero=None, max_terminos=60):
    """Aproxima eˣ = 1 + x + x²/2! + … agregando un término a la vez.

    En cada paso calcula εt (%) contra el valor verdadero y εa (%) contra la aproximación
    anterior; se detiene cuando εa < εs (desde el 2.º término), como en la guía del examen.
    """
    x = _finito(x, "x")
    tolerancia = _finito(tolerancia_porcentual, "La tolerancia εs")
    if tolerancia <= 0:
        raise ValueError("La tolerancia εs debe ser positiva.")
    verdadero = math.exp(x) if valor_verdadero in (None, "") else _finito(valor_verdadero, "El valor verdadero")
    if verdadero == 0:
        raise ValueError("El valor verdadero no puede ser 0: εt dividiría entre cero.")
    filas, aproximacion, termino = [], 0.0, 1.0
    for n in range(max_terminos):
        if n > 0:
            termino = termino * x / n  # xⁿ/n! a partir del término anterior, sin factoriales enormes
        anterior = aproximacion
        aproximacion += termino
        if not math.isfinite(aproximacion):
            raise ValueError("La serie excede el rango finito de float para ese x.")
        error_verdadero = abs((verdadero - aproximacion) / verdadero) * 100
        error_aprox = None if n == 0 or aproximacion == 0 else abs((aproximacion - anterior) / aproximacion) * 100
        filas.append({"terminos": n + 1, "termino": termino, "aproximacion": aproximacion,
                      "error_verdadero": error_verdadero, "error_aproximado": error_aprox})
        if error_aprox is not None and error_aprox < tolerancia:
            return {"x": x, "verdadero": verdadero, "tolerancia": tolerancia, "filas": filas, "convergio": True}
    return {"x": x, "verdadero": verdadero, "tolerancia": tolerancia, "filas": filas, "convergio": False}


def resumen_tipos_error():
    """Devuelve definiciones breves que distinguen fuentes de error numéricas y de modelo."""
    return [
        ("Inherente", "Incertidumbre ya presente en los datos de entrada, por ejemplo una longitud medida con resolución limitada."),
        ("Redondeo", "Diferencia al representar o redondear un valor finito, como 0.1 en binario de precisión finita."),
        ("Truncamiento", "Error al reemplazar un proceso infinito por uno finito, como cortar una serie de Taylor."),
        ("Modelado", "Diferencia entre el fenómeno real y sus ecuaciones idealizadas; no se elimina aumentando la precisión aritmética."),
        ("Absoluto", "|valor verdadero − valor aproximado|."),
        ("Relativo", "Error absoluto dividido entre |valor verdadero|; no está definido si el valor verdadero es cero."),
    ]
