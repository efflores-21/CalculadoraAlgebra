"""Pruebas de los datos listos de la guía del examen (ejercicios 1–131) y de los criterios del examen."""

import unittest
from fractions import Fraction

from backend.biseccion import resolver_biseccion
from backend.ejercicios_examen import EJERCICIOS
from backend.errores_numericos import propagar_error, serie_maclaurin_exp
from backend.factorizacion_lu import factorizar_lu
from backend.guia_examen import buscar_ejercicios
from backend.metodos_iterativos import resolver
from modulos.cargador_examen import CARGADORES


class DatosGuiaExamen(unittest.TestCase):
    def test_estan_los_131_y_el_buscador_los_encuentra(self):
        self.assertEqual(sorted(EJERCICIOS), list(range(1, 132)))
        for numero in (1, 28, 64, 101, 131):
            with self.subTest(numero=numero):
                self.assertTrue(buscar_ejercicios(str(numero)))

    def test_cada_carga_tiene_cargador_y_papel(self):
        for numero, datos in EJERCICIOS.items():
            with self.subTest(numero=numero):
                self.assertTrue(datos["papel"].strip())
                self.assertTrue(datos["boton"].strip())
                for carga in datos["cargas"]:
                    self.assertIn(carga["tipo"], CARGADORES)

    def test_lu_coincide_con_la_guia(self):
        datos = EJERCICIOS[96]["cargas"][0]
        L, U = factorizar_lu([[Fraction(v) for v in fila] for fila in datos["A"]])[:2]
        self.assertEqual(L, [[1, 0, 0], [-2, 1, 0], [0, 1, 1]])
        self.assertEqual(U, [[2, -6, 4], [0, -4, 8], [0, 0, -2]])


class CriteriosDelExamen(unittest.TestCase):
    def test_biseccion_con_ea_porcentual(self):
        # Ejercicio 109: εs = 0.01 % → 13 iteraciones (la tolerancia absoluta 0.0001 daba 14).
        datos = resolver_biseccion("x**3 - 2*x - 5", 2, 3, 0.01, 100, "porcentual")
        self.assertEqual(datos["iteraciones"], 13)
        self.assertAlmostEqual(datos["raiz"], 2.094604, places=6)
        self.assertLess(datos["error_porcentual_final"], 0.01)
        self.assertIsNone(datos["tabla"][0]["error_porcentual"])

    def test_biseccion_5_iteraciones_sin_cumplir(self):
        datos = resolver_biseccion("x**3 - 4*x - 1", 2, 3, 0.01, 5, "porcentual")
        self.assertEqual(datos["iteraciones"], 5)
        self.assertFalse(datos["alcanzada_tolerancia"])

    def test_gauss_seidel_y_jacobi_con_ea_por_variable(self):
        datos = resolver([[10, 2, -1], [-3, -6, 2], [1, 1, 5]], [27, Fraction(-123, 2), Fraction(-43, 2)],
                         [0, 0, 0], 5, 100, reordenar=False, criterio="porcentual")
        self.assertEqual(datos["gauss_seidel"]["iteraciones"], 5)
        self.assertEqual(datos["jacobi"]["iteraciones"], 6)
        ultima = datos["gauss_seidel"]["tabla"][-1]
        self.assertTrue(all(e < 5 for e in ultima["errores_porcentuales"]))

    def test_propagacion_con_cualquier_funcion(self):
        datos = propagar_error(2.5, 0.01, "x**3")
        self.assertAlmostEqual(datos["delta_y_aproximado"], 0.1875)
        self.assertAlmostEqual(datos["delta_y_real"], 0.188251)
        self.assertEqual(datos["derivada_simbolica"], "3*x**2")

    def test_serie_de_maclaurin(self):
        datos = serie_maclaurin_exp(0.5, 0.05, 1.648721)
        self.assertTrue(datos["convergio"])
        self.assertEqual(len(datos["filas"]), 6)
        self.assertAlmostEqual(datos["filas"][-1]["aproximacion"], 1.648698, places=6)


if __name__ == "__main__":
    unittest.main()
