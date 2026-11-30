class ControladorFloristeriaGUI:
    def __init__(self, modelo, vista):
        self.modelo = modelo
        self.vista = vista

        self._conectar_eventos()
        self._refrescar_todo()

    def _conectar_eventos(self):
        self.vista.btn_registrar_arr.clicked.connect(self.registrar_arreglo)
        self.vista.btn_buscar.clicked.connect(self.buscar_arreglos)
        self.vista.btn_mostrar_todos.clicked.connect(self._refrescar_arreglos)
        self.vista.btn_registrar_ped.clicked.connect(self.registrar_pedido)
        self.vista.btn_anular_ped.clicked.connect(self.anular_pedido)
        self.vista.btn_actualizar_reporte.clicked.connect(self._refrescar_reporte)
        self.vista.btn_guardar_salir.clicked.connect(self.guardar_y_salir)

    def _refrescar_arreglos(self):
        self.vista.txt_buscar.clear()
        self.vista.actualizar_tabla_arreglos(self.modelo.arreglos)

    def _refrescar_reporte(self):
        self.vista.mostrar_reporte(self.modelo.reporte())

    def _refrescar_todo(self):
        self.vista.actualizar_tabla_arreglos(self.modelo.arreglos)
        self.vista.actualizar_tabla_pedidos(self.modelo.pedidos)
        self._refrescar_reporte()

    def registrar_arreglo(self):
        try:
            nombre = self.vista.txt_nombre_arr.text()
            precio = float(self.vista.txt_precio_arr.text())
            stock = int(self.vista.txt_stock_arr.text())

            nuevo = self.modelo.registrar_arreglo(nombre, precio, stock)
            self.vista.limpiar_form_arreglo()
            self._refrescar_todo()
            self.vista.mostrar_mensaje(f"Arreglo N.º {nuevo.codigo} registrado correctamente.")
        except ValueError as e:
            msg = str(e) if str(e).startswith("Error:") else "Error: ingrese precio y stock numéricos válidos."
            self.vista.mostrar_error(msg)

    def buscar_arreglos(self):
        texto = self.vista.txt_buscar.text()
        resultados = self.modelo.buscar(texto)
        self.vista.actualizar_tabla_arreglos(resultados)

    def registrar_pedido(self):
        try:
            codigo = int(self.vista.txt_cod_arr_ped.text())
            cantidad = int(self.vista.txt_cant_ped.text())
            domicilio = "si" if self.vista.chk_domicilio.isChecked() else "no"

            pedido, restantes = self.modelo.registrar_pedido(codigo, cantidad, domicilio)
            self.vista.limpiar_form_pedido()
            self._refrescar_todo()
            self.vista.mostrar_mensaje(
                f"Pedido N.º {pedido.numero} registrado. Total: ${pedido.total:.2f}. Quedan {restantes} arreglos."
            )
        except ValueError as e:
            msg = str(e) if str(e).startswith("Error:") else "Error: código y cantidad deben ser números enteros."
            self.vista.mostrar_error(msg)

    def anular_pedido(self):
        try:
            numero = int(self.vista.txt_num_anular.text())
            pedido = self.modelo.anular(numero)
            self.vista.txt_num_anular.clear()
            self._refrescar_todo()
            self.vista.mostrar_mensaje(
                f"Se anula y vuelve(n) {pedido.cantidad} arreglos al código {pedido.codigo_arreglo}."
            )
        except ValueError as e:
            msg = str(e) if str(e).startswith("Error:") else "Error: ingrese un número de pedido entero válido."
            self.vista.mostrar_error(msg)

    def guardar_y_salir(self):
        self.modelo.guardar()
        self.vista.mostrar_mensaje("Datos guardados en arreglos.txt y pedidos.txt.")
        self.vista.close()