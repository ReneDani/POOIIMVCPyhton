import sys
import csv
from pathlib import Path
from PyQt6.QtCore import Qt, QRegularExpression
from PyQt6.QtGui import QPixmap, QIcon, QRegularExpressionValidator, QShortcut, QKeySequence
from PyQt6.QtWidgets import (QApplication, QMainWindow, QMessageBox,
                             QTableWidgetItem, QHeaderView, QAbstractItemView)
from PyQt6.uic import loadUi

CARPETA = Path(__file__).parent
ARCHIVO = CARPETA / "registros.csv"     # aquí se guardan los registros


class VentanaPrincipal(QMainWindow):
    def __init__(self):
        super().__init__()
        loadUi(str(CARPETA / "ventana_principal_pro.ui"), self)

        # 1. Logo e ícono de la ventana
        logo = QPixmap(str(CARPETA / "logo.png"))
        self.label_5.setPixmap(logo.scaledToHeight(56, Qt.TransformationMode.SmoothTransformation))
        self.setWindowIcon(QIcon(str(CARPETA / "logo.png")))

        # 2. Ayudas para el usuario
        self.txt_nombre.setPlaceholderText("Ej.: María José")
        self.txt_apellido.setPlaceholderText("Ej.: Pérez Ordóñez")
        self.txt_cedula.setPlaceholderText("10 dígitos")
        self.txt_cedula.setToolTip("Solo números, 10 dígitos")
        self.pushButton_2.setToolTip("Guardar los datos (Enter)")
        self.pushButton.setToolTip("Borrar el formulario")

        # 3. La cédula solo acepta hasta 10 números
        self.txt_cedula.setValidator(QRegularExpressionValidator(QRegularExpression(r"\d{0,10}")))

        # 4. Botones
        self.pushButton_2.setDefault(True)
        self.pushButton_2.setCursor(Qt.CursorShape.PointingHandCursor)
        self.pushButton.setCursor(Qt.CursorShape.PointingHandCursor)

        # 5. Tabla: columnas que llenan el ancho, filas alternadas, solo lectura
        self.tabla.horizontalHeader().setSectionResizeMode(QHeaderView.ResizeMode.Stretch)
        self.tabla.verticalHeader().setVisible(False)
        self.tabla.setAlternatingRowColors(True)
        self.tabla.setEditTriggers(QAbstractItemView.EditTrigger.NoEditTriggers)
        self.tabla.setSelectionBehavior(QAbstractItemView.SelectionBehavior.SelectRows)

        # 6. Señales
        self.pushButton_2.clicked.connect(self.guardar)
        self.pushButton.clicked.connect(self.limpiar)
        self.btn_eliminar.clicked.connect(self.eliminar)
        # Eliminar solo se activa cuando hay una fila seleccionada
        self.btn_eliminar.setEnabled(False)
        self.btn_eliminar.setCursor(Qt.CursorShape.PointingHandCursor)
        self.btn_eliminar.setToolTip("Eliminar la fila seleccionada (tecla Supr)")
        self.tabla.itemSelectionChanged.connect(
            lambda: self.btn_eliminar.setEnabled(bool(self.tabla.selectedItems())))
        QShortcut(QKeySequence.StandardKey.Delete, self.tabla, activated=self.eliminar)

        self.setMinimumSize(560, 560)
        self.cargar_registros()          # al abrir, muestra lo guardado antes

    # ---------- archivo ----------
    def cargar_registros(self):
        if ARCHIVO.exists():
            with open(ARCHIVO, newline="", encoding="utf-8") as f:
                for fila in csv.reader(f):
                    if len(fila) == 3:
                        self.agregar_fila(*fila)
        self.actualizar_estado("Listo para registrar")

    def guardar_en_archivo(self, nombre, apellido, cedula):
        with open(ARCHIVO, "a", newline="", encoding="utf-8") as f:
            csv.writer(f).writerow([nombre, apellido, cedula])

    def reescribir_archivo(self):
        """Vuelve a escribir el archivo con lo que queda en la tabla."""
        with open(ARCHIVO, "w", newline="", encoding="utf-8") as f:
            escritor = csv.writer(f)
            for fila in range(self.tabla.rowCount()):
                escritor.writerow([self.tabla.item(fila, c).text() for c in range(3)])

    # ---------- tabla ----------
    def agregar_fila(self, nombre, apellido, cedula):
        fila = self.tabla.rowCount()
        self.tabla.insertRow(fila)
        for columna, valor in enumerate([nombre, apellido, cedula]):
            self.tabla.setItem(fila, columna, QTableWidgetItem(valor))

    def cedula_existe(self, cedula):
        for fila in range(self.tabla.rowCount()):
            if self.tabla.item(fila, 2).text() == cedula:
                return True
        return False

    # ---------- validación visual ----------
    def marcar_error(self, caja, hay_error):
        caja.setProperty("error", hay_error)
        caja.style().unpolish(caja)
        caja.style().polish(caja)

    def actualizar_estado(self, mensaje):
        self.statusbar.showMessage(f"{mensaje}  ·  Total: {self.tabla.rowCount()} registros")

    # ---------- botones ----------
    def guardar(self):
        nombre = self.txt_nombre.text().strip()
        apellido = self.txt_apellido.text().strip()
        cedula = self.txt_cedula.text().strip()

        cajas = [(self.txt_nombre, nombre), (self.txt_apellido, apellido), (self.txt_cedula, cedula)]
        for caja, texto in cajas:
            self.marcar_error(caja, texto == "")
        if "" in (nombre, apellido, cedula):
            self.actualizar_estado("Complete los campos marcados en rojo")
            return
        if len(cedula) != 10:
            self.marcar_error(self.txt_cedula, True)
            self.actualizar_estado("La cédula debe tener 10 dígitos")
            return
        if self.cedula_existe(cedula):
            self.marcar_error(self.txt_cedula, True)
            QMessageBox.warning(self, "Cédula repetida", f"Ya existe un registro con la cédula {cedula}.")
            return

        self.agregar_fila(nombre, apellido, cedula)          # 1. a la tabla
        self.guardar_en_archivo(nombre, apellido, cedula)    # 2. al archivo
        self.tabla.scrollToBottom()
        QMessageBox.information(self, "Registro guardado", f"Se registró a {nombre} {apellido}.")
        self.limpiar()
        self.actualizar_estado(f"Guardado: {nombre} {apellido}")

    def eliminar(self):
        fila = self.tabla.currentRow()
        if fila < 0 or not self.tabla.selectedItems():
            self.actualizar_estado("Seleccione una fila para eliminar")
            return
        nombre = f"{self.tabla.item(fila, 0).text()} {self.tabla.item(fila, 1).text()}"
        cedula = self.tabla.item(fila, 2).text()

        # Confirmar antes de borrar: no se puede deshacer
        respuesta = QMessageBox.question(
            self, "Confirmar eliminación",
            f"¿Eliminar el registro de {nombre} (cédula {cedula})?\n\nEsta acción no se puede deshacer.",
            QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No,
            QMessageBox.StandardButton.No)              # "No" queda marcado por seguridad
        if respuesta != QMessageBox.StandardButton.Yes:
            return

        self.tabla.removeRow(fila)       # 1. de la tabla
        self.reescribir_archivo()        # 2. del archivo
        self.tabla.clearSelection()
        self.actualizar_estado(f"Eliminado: {nombre}")

    def limpiar(self):
        for caja in (self.txt_nombre, self.txt_apellido, self.txt_cedula):
            caja.clear()
            self.marcar_error(caja, False)
        self.txt_nombre.setFocus()


app = QApplication(sys.argv)
app.setStyle("Fusion")
app.setStyleSheet((CARPETA / "estilo.qss").read_text(encoding="utf-8"))
ventana = VentanaPrincipal()
ventana.show()
sys.exit(app.exec())
