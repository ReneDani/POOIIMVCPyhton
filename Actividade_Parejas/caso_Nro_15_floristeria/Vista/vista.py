from pathlib import Path
from PyQt6.QtCore import Qt
from PyQt6.QtGui import QIcon, QKeySequence, QPixmap, QShortcut
from PyQt6.QtWidgets import (
    QAbstractItemView,
    QHeaderView,
    QMainWindow,
    QMessageBox,
    QTableWidgetItem,
)
from PyQt6.uic import loadUi

CARPETA_VISTA = Path(__file__).parent


class VentanaFloristeria(QMainWindow):
    def __init__(self):
        super().__init__()
        loadUi(str(CARPETA_VISTA / "ventana_floristeria.ui"), self)

        # 1. Logo e ícono de la ventana (igual que ventana_pro.py)
        ruta_logo = CARPETA_VISTA / "logo.png"
        if ruta_logo.exists():
            logo = QPixmap(str(ruta_logo))
            self.label_5.setPixmap(logo.scaledToHeight(56, Qt.TransformationMode.SmoothTransformation))
            self.setWindowIcon(QIcon(str(ruta_logo)))

        # 2. Ayudas para el usuario
        self.txt_nombre.setPlaceholderText("Ej.: Tulipanes amarillos")
        self.txt_precio.setPlaceholderText("Ej.: 15.50")
        self.txt_stock.setPlaceholderText("Ej.: 10")
        self.txt_buscar.setPlaceholderText("Buscar arreglo por nombre...")
        self.txt_cantidad.setPlaceholderText("Cant.")
        self.txt_cantidad.setMaximumWidth(80)

        self.cajas = {
            "nombre": self.txt_nombre,
            "precio": self.txt_precio,
            "stock": self.txt_stock,
        }

        # 3. Botones y cursores
        self.pushButton_2.setDefault(True)
        for btn in (self.pushButton_2, self.pushButton, self.btn_buscar, self.btn_todos, self.btn_pedir, self.btn_reporte):
            btn.setCursor(Qt.CursorShape.PointingHandCursor)

        self.btn_eliminar.setEnabled(False)
        self.btn_eliminar.setCursor(Qt.CursorShape.PointingHandCursor)

        # 4. Configuración de las tablas (igual que ventana_pro.py)
        for tbl in (self.tabla, self.tabla_pedidos):
            tbl.horizontalHeader().setSectionResizeMode(QHeaderView.ResizeMode.Stretch)
            tbl.verticalHeader().setVisible(False)
            tbl.setAlternatingRowColors(True)
            tbl.setEditTriggers(QAbstractItemView.EditTrigger.NoEditTriggers)
            tbl.setSelectionBehavior(QAbstractItemView.SelectionBehavior.SelectRows)

        # Activar botón Anular solo al seleccionar una fila en tabla_pedidos
        self.tabla_pedidos.itemSelectionChanged.connect(
            lambda: self.btn_eliminar.setEnabled(bool(self.tabla_pedidos.selectedItems()))
        )
        self.setMinimumSize(780, 660)

    def datos_formulario(self):
        return {
            "nombre": self.txt_nombre.text(),
            "precio_txt": self.txt_precio.text(),
            "stock_txt": self.txt_stock.text(),
        }

    def mostrar_arreglos(self, arreglos):
        self.tabla.setRowCount(0)
        for arr in arreglos:
            fila = self.tabla.rowCount()
            self.tabla.insertRow(fila)
            for col, valor in enumerate(arr.como_lista()):
                self.tabla.setItem(fila, col, QTableWidgetItem(valor))

    def mostrar_pedidos(self, pedidos):
        self.tabla_pedidos.setRowCount(0)
        for ped in pedidos:
            fila = self.tabla_pedidos.rowCount()
            self.tabla_pedidos.insertRow(fila)
            for col, valor in enumerate(ped.como_lista()):
                self.tabla_pedidos.setItem(fila, col, QTableWidgetItem(valor))

    def arreglo_seleccionado(self):
        fila = self.tabla.currentRow()
        if fila < 0 or not self.tabla.selectedItems():
            return None
        return int(self.tabla.item(fila, 0).text())

    def pedido_seleccionado(self):
        fila = self.tabla_pedidos.currentRow()
        if fila < 0 or not self.tabla_pedidos.selectedItems():
            return -1
        return fila

    def marcar_errores(self, campos_con_error):
        for nombre, caja in self.cajas.items():
            caja.setProperty("error", nombre in campos_con_error)
            caja.style().unpolish(caja)
            caja.style().polish(caja)

    def mostrar_estado(self, mensaje, total_arreglos=None, total_pedidos=None):
        if total_arreglos is not None and total_pedidos is not None:
            self.statusbar.showMessage(
                f"{mensaje}  ·  Arreglos: {total_arreglos}  ·  Pedidos: {total_pedidos}"
            )
        else:
            self.statusbar.showMessage(mensaje)

    def mostrar_info(self, titulo, texto):
        QMessageBox.information(self, titulo, texto)

    def mostrar_aviso(self, titulo, texto):
        QMessageBox.warning(self, titulo, texto)

    def confirmar(self, texto):
        respuesta = QMessageBox.question(
            self,
            "Confirmar anulación",
            f"{texto}\n\nEsta acción devolverá el stock y no se puede deshacer.",
            QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No,
            QMessageBox.StandardButton.No,
        )
        return respuesta == QMessageBox.StandardButton.Yes

    def limpiar(self):
        for caja in self.cajas.values():
            caja.clear()
        self.marcar_errores([])
        self.txt_nombre.setFocus()