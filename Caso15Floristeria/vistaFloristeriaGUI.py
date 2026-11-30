from PyQt6.QtCore import Qt
from PyQt6.QtWidgets import (
    QCheckBox,
    QFormLayout,
    QGroupBox,
    QHBoxLayout,
    QHeaderView,
    QLabel,
    QLineEdit,
    QMainWindow,
    QMessageBox,
    QPushButton,
    QTableWidget,
    QTableWidgetItem,
    QTabWidget,
    QTextEdit,
    QVBoxLayout,
    QWidget,
)


class VistaFloristeriaGUI(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Floristería Las Flores - Sistema MVC (PyQt6)")
        self.resize(900, 600)

        contenedor = QWidget()
        self.setCentralWidget(contenedor)
        layout_principal = QVBoxLayout(contenedor)

        # Título superior
        titulo = QLabel("🌸 Floristería Las Flores")
        titulo.setStyleSheet("font-size: 20px; font-weight: bold; padding: 6px;")
        layout_principal.addWidget(titulo)

        # Pestañas principales
        self.tabs = QTabWidget()
        layout_principal.addWidget(self.tabs)

        self._construir_tab_arreglos()
        self._construir_tab_pedidos()
        self._construir_tab_reporte()

        # Botón inferior para guardar y salir
        barra_inferior = QHBoxLayout()
        barra_inferior.addStretch()
        self.btn_guardar_salir = QPushButton("💾 Guardar y Salir")
        self.btn_guardar_salir.setStyleSheet("padding: 8px 16px; font-weight: bold;")
        barra_inferior.addWidget(self.btn_guardar_salir)
        layout_principal.addLayout(barra_inferior)

    # --- PESTAÑA 1: ARREGLOS ---
    def _construir_tab_arreglos(self):
        tab = QWidget()
        layout = QVBoxLayout(tab)

        # Formulario de registro
        grupo_form = QGroupBox("Registrar Nuevo Arreglo")
        form = QHBoxLayout(grupo_form)

        self.txt_nombre_arr = QLineEdit()
        self.txt_nombre_arr.setPlaceholderText("Ej. Tulipanes")
        self.txt_precio_arr = QLineEdit()
        self.txt_precio_arr.setPlaceholderText("Precio (Ej. 15.00)")
        self.txt_stock_arr = QLineEdit()
        self.txt_stock_arr.setPlaceholderText("Stock (Ej. 10)")
        self.btn_registrar_arr = QPushButton("➕ Registrar Arreglo")

        form.addWidget(QLabel("Nombre:"))
        form.addWidget(self.txt_nombre_arr)
        form.addWidget(QLabel("Precio:"))
        form.addWidget(self.txt_precio_arr)
        form.addWidget(QLabel("Stock:"))
        form.addWidget(self.txt_stock_arr)
        form.addWidget(self.btn_registrar_arr)
        layout.addWidget(grupo_form)

        # Barra de búsqueda por nombre
        barra_busq = QHBoxLayout()
        self.txt_buscar = QLineEdit()
        self.txt_buscar.setPlaceholderText("Buscar arreglo por nombre...")
        self.btn_buscar = QPushButton("🔍 Buscar")
        self.btn_mostrar_todos = QPushButton("Mostrar Todos")
        barra_busq.addWidget(self.txt_buscar)
        barra_busq.addWidget(self.btn_buscar)
        barra_busq.addWidget(self.btn_mostrar_todos)
        layout.addLayout(barra_busq)

        # Tabla de arreglos
        self.tabla_arreglos = QTableWidget(0, 4)
        self.tabla_arreglos.setHorizontalHeaderLabels(["Código", "Nombre", "Precio ($)", "Stock"])
        self.tabla_arreglos.horizontalHeader().setSectionResizeMode(QHeaderView.ResizeMode.Stretch)
        self.tabla_arreglos.setEditTriggers(QTableWidget.EditTrigger.NoEditTriggers)
        self.tabla_arreglos.setSelectionBehavior(QTableWidget.SelectionBehavior.SelectRows)
        layout.addWidget(self.tabla_arreglos)

        self.tabs.addTab(tab, "💐 Arreglos")

    # --- PESTAÑA 2: PEDIDOS ---
    def _construir_tab_pedidos(self):
        tab = QWidget()
        layout = QVBoxLayout(tab)

        # Formulario de nuevo pedido
        grupo_ped = QGroupBox("Registrar Pedido")
        form = QHBoxLayout(grupo_ped)

        self.txt_cod_arr_ped = QLineEdit()
        self.txt_cod_arr_ped.setPlaceholderText("Código Arreglo")
        self.txt_cant_ped = QLineEdit()
        self.txt_cant_ped.setPlaceholderText("Cantidad")
        self.chk_domicilio = QCheckBox("A domicilio (+$3.00)")
        self.btn_registrar_ped = QPushButton("🛒 Registrar Pedido")

        form.addWidget(QLabel("Cód. Arreglo:"))
        form.addWidget(self.txt_cod_arr_ped)
        form.addWidget(QLabel("Cantidad:"))
        form.addWidget(self.txt_cant_ped)
        form.addWidget(self.chk_domicilio)
        form.addWidget(self.btn_registrar_ped)
        layout.addWidget(grupo_ped)

        # Anular pedido
        grupo_anul = QGroupBox("Anular Pedido")
        form_anul = QHBoxLayout(grupo_anul)
        self.txt_num_anular = QLineEdit()
        self.txt_num_anular.setPlaceholderText("N.º de pedido (o selecciona una fila abajo)")
        self.btn_anular_ped = QPushButton("❌ Anular Pedido")
        form_anul.addWidget(QLabel("N.º Pedido:"))
        form_anul.addWidget(self.txt_num_anular)
        form_anul.addWidget(self.btn_anular_ped)
        layout.addWidget(grupo_anul)

        # Tabla de pedidos
        self.tabla_pedidos = QTableWidget(0, 7)
        self.tabla_pedidos.setHorizontalHeaderLabels(
            ["N.º", "Cód. Arreglo", "Cantidad", "Domicilio", "Total ($)", "Fecha", "Estado"]
        )
        self.tabla_pedidos.horizontalHeader().setSectionResizeMode(QHeaderView.ResizeMode.Stretch)
        self.tabla_pedidos.setEditTriggers(QTableWidget.EditTrigger.NoEditTriggers)
        self.tabla_pedidos.setSelectionBehavior(QTableWidget.SelectionBehavior.SelectRows)
        self.tabla_pedidos.cellClicked.connect(self._seleccionar_pedido_en_tabla)
        layout.addWidget(self.tabla_pedidos)

        self.tabs.addTab(tab, "📦 Pedidos")

    # --- PESTAÑA 3: REPORTE GENERAL ---
    def _construir_tab_reporte(self):
        tab = QWidget()
        layout = QVBoxLayout(tab)

        self.btn_actualizar_reporte = QPushButton("🔄 Actualizar Reporte")
        self.txt_reporte = QTextEdit()
        self.txt_reporte.setReadOnly(True)
        self.txt_reporte.setStyleSheet("font-family: Consolas, monospace; font-size: 14px;")

        layout.addWidget(self.btn_actualizar_reporte)
        layout.addWidget(self.txt_reporte)

        self.tabs.addTab(tab, "📊 Reporte General")

    # --- MÉTODOS DE ACTUALIZACIÓN VISUAL ---
    def actualizar_tabla_arreglos(self, arreglos):
        self.tabla_arreglos.setRowCount(0)
        for fila, arr in enumerate(arreglos):
            self.tabla_arreglos.insertRow(fila)
            self.tabla_arreglos.setItem(fila, 0, QTableWidgetItem(str(arr.codigo)))
            self.tabla_arreglos.setItem(fila, 1, QTableWidgetItem(arr.nombre))
            self.tabla_arreglos.setItem(fila, 2, QTableWidgetItem(f"{arr.precio:.2f}"))
            self.tabla_arreglos.setItem(fila, 3, QTableWidgetItem(str(arr.stock)))

    def actualizar_tabla_pedidos(self, pedidos):
        self.tabla_pedidos.setRowCount(0)
        for fila, ped in enumerate(pedidos):
            self.tabla_pedidos.insertRow(fila)
            self.tabla_pedidos.setItem(fila, 0, QTableWidgetItem(str(ped.numero)))
            self.tabla_pedidos.setItem(fila, 1, QTableWidgetItem(str(ped.codigo_arreglo)))
            self.tabla_pedidos.setItem(fila, 2, QTableWidgetItem(str(ped.cantidad)))
            self.tabla_pedidos.setItem(fila, 3, QTableWidgetItem(ped.domicilio))
            self.tabla_pedidos.setItem(fila, 4, QTableWidgetItem(f"{ped.total:.2f}"))
            self.tabla_pedidos.setItem(fila, 5, QTableWidgetItem(ped.fecha))
            self.tabla_pedidos.setItem(fila, 6, QTableWidgetItem(ped.estado))

    def mostrar_reporte(self, datos):
        lineas = [
            "=== REPORTE GENERAL - FLORISTERÍA LAS FLORES ===",
            f"Arreglos registrados : {datos['total_arreglos']}",
            f"Unidades en stock    : {datos['stock_total']}",
            f"Pedidos activos      : {datos['pedidos_activos']}",
            f"Pedidos anulados     : {datos['pedidos_anulados']}",
            f"Total vendido        : ${datos['total_vendido']:.2f}",
            "",
            "Arreglos con stock menor a 5:",
        ]
        if datos["stock_bajo"]:
            for arr in datos["stock_bajo"]:
                lineas.append(f"  - [{arr.codigo}] {arr.nombre} (Stock: {arr.stock})")
        else:
            lineas.append("  Ninguno.")

        self.txt_reporte.setText("\n".join(lineas))

    def _seleccionar_pedido_en_tabla(self, fila, _columna):
        item = self.tabla_pedidos.item(fila, 0)
        if item:
            self.txt_num_anular.setText(item.text())

    def limpiar_form_arreglo(self):
        self.txt_nombre_arr.clear()
        self.txt_precio_arr.clear()
        self.txt_stock_arr.clear()

    def limpiar_form_pedido(self):
        self.txt_cod_arr_ped.clear()
        self.txt_cant_ped.clear()
        self.chk_domicilio.setChecked(False)

    def mostrar_mensaje(self, texto):
        QMessageBox.information(self, "Información", texto)

    def mostrar_error(self, texto):
        QMessageBox.warning(self, "Error de validación", texto)