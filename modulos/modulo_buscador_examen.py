"""Buscador rápido y panel lateral de referencia paso a paso."""

from __future__ import annotations
import customtkinter as ctk

from backend.ejercicios_examen import obtener as obtener_datos_examen
from backend.guia_examen import buscar_ejercicios
from modulos._comun import COLOR, RADIO, etiqueta, fuente, fuente_mono, tarjeta

ANCHO_PANEL, ANCHO_MINIMIZADO = 430, 58


class PanelGuiaLateral(ctk.CTkFrame):
    """Panel derecho fijo que muestra la referencia paso a paso junto al módulo."""

    def __init__(self, master, on_cambiar=None, on_cerrar=None, on_cargar=None, **kwargs):
        super().__init__(
            master,
            width=ANCHO_PANEL,
            fg_color=COLOR["fondo_secundario"],
            corner_radius=0,
            **kwargs,
        )
        self.grid_propagate(False)
        self.on_cambiar = on_cambiar
        self.on_cerrar = on_cerrar
        self.on_cargar = on_cargar
        self.minimizado = False
        self._datos = None
        self._botones_carga = []

        self.grid_columnconfigure(0, weight=1)
        self.grid_rowconfigure(1, weight=1)

        # Barra superior
        barra = ctk.CTkFrame(self, fg_color="transparent")
        barra.grid(row=0, column=0, sticky="ew", padx=14, pady=(14, 8))
        barra.grid_columnconfigure(0, weight=1)
        self.barra = barra

        # Vista minimizada: solo una pestañita vertical para volver a abrir la guía.
        self.boton_restaurar = ctk.CTkButton(
            self, text="◀\nG\nU\nÍ\nA", width=42, height=150, corner_radius=RADIO["sm"],
            fg_color=COLOR["primario"], hover_color=COLOR["interaccion"], text_color=COLOR["texto_acento"],
            font=fuente(12, negrita=True), command=self.restaurar,
        )
        self.etiqueta_minimizada = ctk.CTkLabel(self, text="", font=fuente(11, negrita=True),
                                                text_color=COLOR["gris"])

        self.lbl_encabezado = ctk.CTkLabel(
            barra,
            text="REFERENCIA",
            font=fuente(13, negrita=True),
            text_color=COLOR["acento"],
            anchor="w",
        )
        self.lbl_encabezado.grid(row=0, column=0, sticky="w")

        ctk.CTkButton(
            barra,
            text="Buscar",
            width=66,
            height=28,
            corner_radius=RADIO["sm"],
            fg_color="transparent",
            border_width=1,
            border_color=COLOR["borde"],
            text_color=COLOR["texto"],
            hover_color=COLOR["hover_claro"],
            font=fuente(11, negrita=True),
            command=self._cambiar,
        ).grid(row=0, column=1, padx=(0, 6))

        ctk.CTkButton(
            barra,
            text="— Minimizar",
            width=92,
            height=28,
            corner_radius=RADIO["sm"],
            fg_color="transparent",
            border_width=1,
            border_color=COLOR["borde"],
            text_color=COLOR["texto"],
            hover_color=COLOR["hover_claro"],
            font=fuente(11, negrita=True),
            command=self.minimizar,
        ).grid(row=0, column=2, padx=(0, 6))

        ctk.CTkButton(
            barra,
            text="✕",
            width=28,
            height=28,
            corner_radius=RADIO["sm"],
            fg_color="transparent",
            text_color=COLOR["gris"],
            hover_color=COLOR["hover_claro"],
            font=fuente(12, negrita=True),
            command=self._cerrar,
        ).grid(row=0, column=3)

        # Contenido desplazable
        self.scroll = ctk.CTkScrollableFrame(self, fg_color="transparent")
        self.scroll.grid(row=1, column=0, sticky="nsew", padx=8, pady=(0, 12))
        self.scroll.grid_columnconfigure(0, weight=1)

    def _cambiar(self):
        if self.on_cambiar:
            self.on_cambiar()

    def _cerrar(self):
        if self.on_cerrar:
            self.on_cerrar()

    def minimizar(self):
        """Esconde la guía y deja solo una pestañita para reabrirla (no estorba al resolver)."""
        self.minimizado = True
        self.barra.grid_remove()
        self.scroll.grid_remove()
        self.configure(width=ANCHO_MINIMIZADO)
        self.boton_restaurar.grid(row=0, column=0, padx=8, pady=(14, 6), sticky="n")
        self.etiqueta_minimizada.grid(row=1, column=0, sticky="n")

    def restaurar(self):
        """Vuelve a mostrar la guía completa."""
        self.minimizado = False
        self.boton_restaurar.grid_remove()
        self.etiqueta_minimizada.grid_remove()
        self.configure(width=ANCHO_PANEL)
        self.barra.grid()
        self.scroll.grid()

    def _cargar(self, indice):
        """Pide a la ventana principal que llene las casillas con la parte elegida."""
        if not self._datos or not self.on_cargar:
            return
        self.on_cargar(self._datos["modulo"], self._datos["cargas"][indice])
        for i, boton in enumerate(self._botones_carga):
            activo = i == indice
            boton.configure(fg_color=COLOR["primario"] if activo else "transparent",
                            text_color=COLOR["texto_acento"] if activo else COLOR["texto"])

    def _seccion(self, fila, titulo, color_titulo):
        caja = tarjeta(self.scroll)
        caja.grid(row=fila, column=0, sticky="ew", padx=4, pady=5)
        caja.grid_columnconfigure(0, weight=1)
        ctk.CTkLabel(caja, text=titulo, font=fuente(11, negrita=True), text_color=color_titulo,
                     anchor="w").grid(row=0, column=0, sticky="ew", padx=12, pady=(10, 4))
        return caja

    def _mostrar_datos_listos(self, item, datos):
        """Secciones del ejercicio con datos cargados: partes, botón, papel y cómo leer la respuesta."""
        self._datos = datos
        self._botones_carga = []
        numero = datos["numero"]
        self.lbl_encabezado.configure(text=f"EJERCICIO #{numero}")
        self.etiqueta_minimizada.configure(text=f"#{numero}")

        resumen = tarjeta(self.scroll)
        resumen.grid(row=0, column=0, sticky="ew", padx=4, pady=(0, 8))
        resumen.grid_columnconfigure(0, weight=1)
        color_badge = "#B45309" if datos["tipo"] == "Problema" else COLOR["acento"]
        ctk.CTkLabel(resumen, text=f"  {datos['tipo']}  ·  {item['modulo']}  ", font=fuente(11, negrita=True),
                     fg_color=color_badge, text_color=COLOR["texto_acento"],
                     corner_radius=RADIO["sm"]).grid(row=0, column=0, sticky="w", padx=12, pady=(12, 6))
        ctk.CTkLabel(resumen, text=item["tema"], font=fuente(13, negrita=True), text_color=COLOR["texto"],
                     anchor="w", justify="left", wraplength=ANCHO_PANEL - 120).grid(
            row=1, column=0, sticky="ew", padx=12, pady=(0, 12))

        caja = self._seccion(1, "1. DATOS YA CARGADOS EN LAS CASILLAS", "#34D399")
        if datos["cargas"]:
            texto = ("Ya puse los valores. Solo revisa y pulsa el botón." if len(datos["cargas"]) == 1 else
                     "Este ejercicio tiene varias partes o pasos. Ya cargué la primera; "
                     "toca cada botón para cargar la siguiente:")
            etiqueta(caja, texto, tamano=12, color="texto", wraplength=ANCHO_PANEL - 120, justify="left").grid(
                row=1, column=0, sticky="ew", padx=12, pady=(0, 6))
            for indice, carga in enumerate(datos["cargas"]):
                boton = ctk.CTkButton(
                    caja, text=carga["etiqueta"], height=30, anchor="w", corner_radius=RADIO["sm"],
                    fg_color=COLOR["primario"] if indice == 0 else "transparent", border_width=1,
                    border_color=COLOR["borde"], hover_color=COLOR["interaccion"],
                    text_color=COLOR["texto_acento"] if indice == 0 else COLOR["texto"],
                    font=fuente(12, negrita=True), command=lambda i=indice: self._cargar(i),
                )
                boton.grid(row=2 + indice, column=0, sticky="ew", padx=12, pady=2)
                self._botones_carga.append(boton)
            ctk.CTkLabel(caja, text="").grid(row=50, column=0, pady=2)
        else:
            etiqueta(caja, "Este ejercicio es de análisis: no hay que cargar datos. La respuesta está abajo.",
                     tamano=12, color="texto", wraplength=ANCHO_PANEL - 120, justify="left").grid(
                row=1, column=0, sticky="ew", padx=12, pady=(0, 12))

        caja = self._seccion(2, "2. QUÉ BOTÓN PRESIONAR", "#FBBF24")
        ctk.CTkLabel(caja, text=datos["boton"], font=fuente(12), text_color="#FDE68A", anchor="w",
                     justify="left", wraplength=ANCHO_PANEL - 120).grid(row=1, column=0, sticky="ew", padx=12,
                                                                     pady=(0, 12))

        caja = self._seccion(3, "3. 📝 COPIA ESTO EN EL PAPEL", COLOR["acento"])
        lineas = datos["papel"].split("\n")
        papel = ctk.CTkTextbox(caja, font=fuente_mono(11), wrap="none", fg_color=COLOR["suave"],
                               text_color=COLOR["texto"], height=min(560, 17 * len(lineas) + 24),
                               border_width=0, corner_radius=RADIO["sm"])
        papel.insert("1.0", datos["papel"])
        papel.configure(state="disabled")
        papel.grid(row=1, column=0, sticky="ew", padx=8, pady=(0, 10))

        caja = self._seccion(4, "4. CÓMO LEER LA RESPUESTA", "#34D399")
        ctk.CTkLabel(caja, text=item["respuesta_final"] + "\n\nCuando termines, pulsa «— Minimizar» para "
                     "esconder esta guía.", font=fuente(12), text_color="#A7F3D0", anchor="w",
                     justify="left", wraplength=ANCHO_PANEL - 120).grid(row=1, column=0, sticky="ew",
                                                                     padx=12, pady=(0, 12))

    def mostrar_ejercicio(self, item: dict):
        """Renderiza las 4 secciones paso a paso del ejercicio seleccionado."""
        for widget in self.scroll.winfo_children():
            widget.destroy()
        if self.minimizado:
            self.restaurar()
        datos = obtener_datos_examen(item.get("numero_buscado")) if "numero_buscado" in item else None
        if datos:
            self._mostrar_datos_listos(item, datos)
            return
        self._datos = None

        ini, fin = item["rango"]
        rango_txt = f"#{ini}" if ini == fin else f"#{ini}–#{fin}"
        if "numero_buscado" in item:
            titulo = f"EJERCICIO #{item['numero_buscado']}"
            sub = f"Bloque {rango_txt}  •  {item['tipo']}"
        else:
            titulo = f"EJERCICIOS {rango_txt}"
            sub = item["tipo"]

        self.lbl_encabezado.configure(text=titulo)

        # Tarjeta de resumen
        resumen = tarjeta(self.scroll)
        resumen.grid(row=0, column=0, sticky="ew", padx=4, pady=(0, 10))
        resumen.grid_columnconfigure(0, weight=1)

        color_badge = "#B45309" if item["tipo"] == "Problema" else COLOR["acento"]
        ctk.CTkLabel(
            resumen,
            text=f"  {sub}  ",
            font=fuente(11, negrita=True),
            fg_color=color_badge,
            text_color=COLOR["texto_acento"],
            corner_radius=RADIO["sm"],
        ).grid(row=0, column=0, sticky="w", padx=12, pady=(12, 6))

        ctk.CTkLabel(
            resumen,
            text=item["tema"],
            font=fuente(13, negrita=True),
            text_color=COLOR["texto"],
            anchor="w",
            justify="left",
            wraplength=275,
        ).grid(row=1, column=0, sticky="ew", padx=12, pady=(0, 4))

        etiqueta(
            resumen,
            f"Módulo: {item['modulo']}",
            tamano=11,
            color="gris",
            wraplength=275,
            justify="left",
        ).grid(row=2, column=0, sticky="ew", padx=12, pady=(0, 12))

        # 4 bloques guiados
        secciones = (
            ("1. CONFIGURAR ARRIBA", item["configurar"], COLOR["acento"], COLOR["texto"]),
            ("2. DÓNDE METER LOS VALORES", item["donde_poner"], COLOR["acento"], COLOR["texto"]),
            ("3. QUÉ BOTÓN PRESIONAR", item["boton"], "#FBBF24", "#FDE68A"),
            ("4. RESPUESTA FINAL", item["respuesta_final"], "#34D399", "#A7F3D0"),
        )

        for idx, (cab, cuerpo, color_cab, color_txt) in enumerate(secciones, start=1):
            caja = tarjeta(self.scroll)
            caja.grid(row=idx, column=0, sticky="ew", padx=4, pady=5)
            caja.grid_columnconfigure(0, weight=1)

            ctk.CTkLabel(
                caja,
                text=cab,
                font=fuente(11, negrita=True),
                text_color=color_cab,
                anchor="w",
            ).grid(row=0, column=0, sticky="ew", padx=12, pady=(10, 4))

            ctk.CTkLabel(
                caja,
                text=cuerpo,
                font=fuente(12),
                text_color=color_txt,
                anchor="w",
                justify="left",
                wraplength=275,
            ).grid(row=1, column=0, sticky="ew", padx=12, pady=(0, 12))


class BuscadorExamenFrame(ctk.CTkFrame):
    """Buscador para localizar un ejercicio o tema y abrir su módulo."""

    def __init__(self, master, on_seleccionar=None, consulta_inicial: str = "", **kwargs):
        super().__init__(master, fg_color=COLOR["fondo"], **kwargs)
        self.on_seleccionar = on_seleccionar
        self._resultados_actuales: list[dict] = []

        self._construir_ui()
        if consulta_inicial:
            self.entrada.insert(0, consulta_inicial)
        self._actualizar_resultados()

    def _construir_ui(self):
        self.grid_columnconfigure(0, weight=1)
        self.grid_rowconfigure(2, weight=1)

        cabecera = ctk.CTkFrame(self, fg_color="transparent")
        cabecera.grid(row=0, column=0, sticky="ew", padx=18, pady=(16, 8))
        etiqueta(cabecera, "REFERENCIA RÁPIDA", tamano=10, negrita=True, color="acento").pack(anchor="w")
        ctk.CTkLabel(
            cabecera,
            text="Buscar",
            font=fuente(20, negrita=True),
            text_color=COLOR["texto"],
            anchor="w",
        ).pack(anchor="w")

        barra = ctk.CTkFrame(self, fg_color="transparent")
        barra.grid(row=1, column=0, sticky="ew", padx=18, pady=(0, 10))
        barra.grid_columnconfigure(0, weight=1)

        self.entrada = ctk.CTkEntry(
            barra,
            placeholder_text="Buscar por número (ej. 31, 64) o tema (cramer, lu, inversa)…",
            height=42,
            corner_radius=RADIO["md"],
            border_color=COLOR["borde"],
            font=fuente(13),
        )
        self.entrada.grid(row=0, column=0, sticky="ew", padx=(0, 8))
        self.entrada.bind("<KeyRelease>", lambda _e=None: self._actualizar_resultados())
        self.entrada.bind("<Return>", self._abrir_primer_resultado)

        ctk.CTkButton(
            barra,
            text="Limpiar",
            width=84,
            height=42,
            corner_radius=RADIO["md"],
            fg_color="transparent",
            border_width=1,
            border_color=COLOR["borde"],
            text_color=COLOR["texto"],
            hover_color=COLOR["hover_claro"],
            font=fuente(12),
            command=self._limpiar,
        ).grid(row=0, column=1)

        self.scroll = ctk.CTkScrollableFrame(self, fg_color="transparent")
        self.scroll.grid(row=2, column=0, sticky="nsew", padx=14, pady=(0, 14))
        self.scroll.grid_columnconfigure(0, weight=1)

        self.after(80, self.entrada.focus_set)

    def establecer_consulta(self, texto: str):
        """Reemplaza el texto buscado y actualiza resultados."""
        self.entrada.delete(0, "end")
        if texto:
            self.entrada.insert(0, texto)
        self._actualizar_resultados()
        self.entrada.focus_set()

    def _limpiar(self):
        self.establecer_consulta("")

    def _abrir_primer_resultado(self, _event=None):
        if self._resultados_actuales and self.on_seleccionar:
            self.on_seleccionar(self._resultados_actuales[0])

    def _actualizar_resultados(self):
        for widget in self.scroll.winfo_children():
            widget.destroy()

        self._resultados_actuales = buscar_ejercicios(self.entrada.get())

        if not self._resultados_actuales:
            etiqueta(
                self.scroll,
                "Sin resultados. Prueba con un número o una palabra clave (lu, cramer, biseccion, inversa…).",
                tamano=13,
                color="gris",
                wraplength=680,
                justify="left",
            ).grid(row=0, column=0, sticky="w", padx=12, pady=18)
            return

        for idx, item in enumerate(self._resultados_actuales):
            self._crear_tarjeta(idx, item)

    def _crear_tarjeta(self, row: int, item: dict):
        card = tarjeta(self.scroll)
        card.grid(row=row, column=0, sticky="ew", padx=4, pady=6)
        card.grid_columnconfigure(0, weight=1)

        ini, fin = item["rango"]
        rango_txt = f"Ejercicio #{ini}" if ini == fin else f"Ejercicios #{ini} – #{fin}"
        if "numero_buscado" in item:
            rango_txt = f"EJERCICIO #{item['numero_buscado']}  ({rango_txt})"

        top = ctk.CTkFrame(card, fg_color="transparent")
        top.grid(row=0, column=0, sticky="ew", padx=16, pady=(14, 4))
        top.grid_columnconfigure(0, weight=1)

        ctk.CTkLabel(
            top,
            text=f"{rango_txt}  •  {item['unidad']}",
            font=fuente(13, negrita=True),
            text_color=COLOR["texto"],
            anchor="w",
        ).grid(row=0, column=0, sticky="w")

        color_badge = "#B45309" if item["tipo"] == "Problema" else COLOR["acento"]
        ctk.CTkLabel(
            top,
            text=f"  {item['tipo']}  ",
            font=fuente(11, negrita=True),
            fg_color=color_badge,
            text_color=COLOR["texto_acento"],
            corner_radius=RADIO["sm"],
        ).grid(row=0, column=1, sticky="e")

        ctk.CTkLabel(
            card,
            text=item["tema"],
            font=fuente(14, negrita=True),
            text_color=COLOR["acento"],
            anchor="w",
            wraplength=680,
            justify="left",
        ).grid(row=1, column=0, sticky="ew", padx=16, pady=(0, 6))

        ctk.CTkLabel(
            card,
            text=f"Módulo: {item['modulo']}   |   {item['boton']}",
            font=fuente(12, negrita=True),
            text_color=COLOR["texto"],
            anchor="w",
            wraplength=680,
            justify="left",
        ).grid(row=2, column=0, sticky="ew", padx=16, pady=(0, 10))

        if self.on_seleccionar:
            ctk.CTkButton(
                card,
                text=f"Abrir {item['modulo']}  →",
                height=34,
                corner_radius=RADIO["sm"],
                fg_color=COLOR["primario"],
                hover_color=COLOR["interaccion"],
                text_color=COLOR["texto_acento"],
                font=fuente(12, negrita=True),
                command=lambda elegido=item: self.on_seleccionar(elegido),
            ).grid(row=3, column=0, sticky="e", padx=16, pady=(0, 14))


def abrir_buscador_rapido(master, on_seleccionar=None, consulta_inicial: str = "") -> ctk.CTkToplevel:
    """Abre el buscador en ventana emergente."""
    ventana = ctk.CTkToplevel(master)
    ventana.title("Buscar")
    ventana.geometry("780x600")
    ventana.minsize(640, 460)
    ventana.configure(fg_color=COLOR["fondo"])
    ventana.transient(master)

    def _seleccionar_y_cerrar(item: dict):
        if on_seleccionar:
            on_seleccionar(item)
        ventana.destroy()

    frame = BuscadorExamenFrame(
        ventana,
        on_seleccionar=_seleccionar_y_cerrar if on_seleccionar else None,
        consulta_inicial=consulta_inicial,
    )
    frame.pack(fill="both", expand=True)
    ventana.buscador = frame
    ventana.bind("<Escape>", lambda _e=None: ventana.destroy())
    return ventana