from PyQt6.QtGui import QKeySequence, QShortcut


class ControladorFloristeria:
    def __init__(self, vista, modelo):
        self.vista = vista
        self.modelo = modelo

        # Conectar señales
        self.vista.pushButton_2.clicked.connect(self.guardar)
        self.vista.pushButton.clicked.connect(self.vista.limpiar)
        self.vista.btn_buscar.clicked.connect(self.buscar)
        self.vista.btn_todos.clicked.connect(self.refrescar)
        self.vista.btn_pedir.clicked.connect(self.pedir)
        self.vista.btn_eliminar.clicked.connect(self.anular)
        self.vista.btn_reporte.clicked.connect(self.ver_reporte)
        QShortcut(QKeySequence.StandardKey.Delete, self.vista.tabla_pedidos, activated=self.anular)

        # Mostrar datos iniciales al abrir
        self.refrescar("Listo para registrar")

    def refrescar(self, mensaje="Datos actualizados"):
        self.vista.mostrar_arreglos(self.modelo.arreglos)
        self.vista.mostrar_pedidos(self.modelo.pedidos)
        self.vista.mostrar_estado(mensaje, len(self.modelo.arreglos), len(self.modelo.pedidos))

    def guardar(self):
        datos = self.vista.datos_formulario()
        errores = self.modelo.validar_arreglo(**datos)
        self.vista.marcar_errores([campo for campo, _ in errores])

        if errores:
            self.vista.mostrar_estado(errores[0][1])
            return

        try:
            nuevo = self.modelo.registrar_arreglo(
                datos["nombre"], float(datos["precio_txt"]), int(datos["stock_txt"])
            )
        except ValueError as error:
            self.vista.mostrar_aviso("Error al registrar", str(error))
            return

        self.vista.limpiar()
        self.refrescar(f"Guardado: {nuevo.nombre}")
        self.vista.mostrar_info("Arreglo guardado", f"Se registró '{nuevo.nombre}' con código {nuevo.codigo}.")

    def buscar(self):
        texto = self.vista.txt_buscar.text()
        encontrados = self.modelo.buscar(texto)
        self.vista.mostrar_arreglos(encontrados)
        self.vista.mostrar_estado(f"Coincidencias encontradas: {len(encontrados)}")

    def pedir(self):
        codigo = self.vista.arreglo_seleccionado()
        if codigo is None:
            self.vista.mostrar_aviso("Seleccione un arreglo", "Haga clic en un arreglo de la tabla superior.")
            return

        try:
            cantidad = int(self.vista.txt_cantidad.text().strip())
        except ValueError:
            self.vista.mostrar_aviso("Cantidad inválida", "Ingrese un número entero mayor que 0.")
            return

        domicilio = self.vista.chk_domicilio.isChecked()
        try:
            pedido, restantes = self.modelo.registrar_pedido(codigo, cantidad, domicilio)
        except ValueError as error:
            self.vista.mostrar_aviso("No se pudo registrar el pedido", str(error))
            return

        self.vista.txt_cantidad.clear()
        self.vista.chk_domicilio.setChecked(False)
        self.refrescar(f"Pedido N.º {pedido.numero} registrado (${pedido.total:.2f})")
        self.vista.mostrar_info(
            "Pedido registrado",
            f"Pedido N.º {pedido.numero} registrado.\nTotal: ${pedido.total:.2f}\nQuedan {restantes} arreglos.",
        )

    def anular(self):
        indice = self.vista.pedido_seleccionado()
        if indice < 0:
            self.vista.mostrar_estado("Seleccione un pedido de la tabla inferior para anular")
            return

        pedido = self.modelo.pedidos[indice]
        if not self.vista.confirmar(f"¿Anular el pedido N.º {pedido.numero} (Total: ${pedido.total:.2f})?"):
            return

        try:
            anulado = self.modelo.anular(indice)
        except ValueError as error:
            self.vista.mostrar_aviso("No se pudo anular", str(error))
            return

        self.vista.tabla_pedidos.clearSelection()
        self.refrescar(f"Pedido N.º {anulado.numero} anulado")
        self.vista.mostrar_info(
            "Pedido anulado",
            f"Se anuló el pedido N.º {anulado.numero} y volvieron {anulado.cantidad} arreglos al código {anulado.codigo_arreglo}.",
        )

    def ver_reporte(self):
        self.vista.mostrar_info("Reporte General - Floristería", self.modelo.reporte())