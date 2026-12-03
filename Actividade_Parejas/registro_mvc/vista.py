from pathlib import Path
from PyQt6.QtCore import QRegularExpression, Qt
from PyQt6.QtGui import QIcon, QPixmap, QRegularExpressionValidator
from PyQt6.QtWidgets import (
    QAbstractItemView,
    QHeaderView,
    QMainWindow,
    QMessageBox,
    QTableWidgetItem,
)
from PyQt6.uic import loadUi
from modelo import ESTADOS_CIVILES

CARPETA = Path(__file__).parent


class VentanaRegistro(QMainWindow):
    def __init__(self):
        super().__init__()
        loadUi(str(CARPETA / "ventana_registro.ui"), self)

        # Logo e ícono
        ruta_logo = CARPETA / "logo.png"
        if ruta_logo.exists():
            logo = QPixmap(str(ruta_logo))
            self.label_5.setPixmap(logo.scaledToHeight(56, Qt.TransformationMode.SmoothTransformation))
            self.setWindowIcon(QIcon(str(ruta_logo)))

        # Placeholders y validadores de entrada
        self.txt_nombre.setPlaceholderText("Ej.: María José")
        self.txt_apellido.setPlaceholderText("Ej.: Pérez Ordóñez")
        self.txt_cedula.setPlaceholderText("10 dígitos")
        self.txt_celular.setPlaceholderText("Ej.: 0991234567")
        self.txt_direccion.setPlaceholderText("Ej.: Av. Huayna Cápac y Calle Larga, Cuenca")

        solo_10_digitos = QRegularExpressionValidator(QRegularExpression(r"\d{0,10}"))
        self.txt_cedula.setValidator(solo_10_digitos)
        self.txt_celular.setValidator(solo_10_digitos)

        # ComboBox
        self.cmb_estado_civil.addItem("Seleccione...")
        self.cmb_estado_civil.addItems(ESTADOS_CIVILES)

        # Diccionario de widgets para marcar errores en rojo
        self.cajas = {
            "nombre": self.txt_nombre,
            "apellido": self.txt_apellido,
            "cedula": self.txt_cedula,
            "celular": self.txt_celular,
            "direccion": self.txt_direccion,
            "estado_civil": self.cmb_estado_civil,
            "genero": self.grupo_genero,
            "terminos": self.chk_terminos,
        }

        # Botones y tabla
        self.pushButton_2.setDefault(True)
        self.pushButton_2.setCursor(Qt.CursorShape.PointingHandCursor)
        self.pushButton.setCursor(Qt.CursorShape.PointingHandCursor)
        self.btn_eliminar.setEnabled(False)
        self.btn_eliminar.setCursor(Qt.CursorShape.PointingHandCursor)

        self.tabla.horizontalHeader().setSectionResizeMode(QHeaderView.ResizeMode.Stretch)
        self.tabla.verticalHeader().setVisible(False)
        self.tabla.setAlternatingRowColors(True)
        self.tabla.setEditTriggers(QAbstractItemView.EditTrigger.NoEditTriggers)
        self.tabla.setSelectionBehavior(QAbstractItemView.SelectionBehavior.SelectRows)
        self.tabla.itemSelectionChanged.connect(
            lambda: self.btn_eliminar.setEnabled(bool(self.tabla.selectedItems()))
        )

        self.setMinimumSize(700, 680)

    def datos_formulario(self):
        genero = ""
        if self.rb_masculino.isChecked():
            genero = "Masculino"
        elif self.rb_femenino.isChecked():
            genero = "Femenino"

        estado = self.cmb_estado_civil.currentText()
        if estado == "Seleccione...":
            estado = ""

        return {
            "nombre": self.txt_nombre.text(),
            "apellido": self.txt_apellido.text(),
            "cedula": self.txt_cedula.text(),
            "celular": self.txt_celular.text(),
            "direccion": self.txt_direccion.text(),
            "estado_civil": estado,
            "genero": genero,
            "acepta_terminos": self.chk_terminos.isChecked(),
        }

    def mostrar_estudiantes(self, estudiantes):
        self.tabla.setRowCount(0)
        for e in estudiantes:
            fila = self.tabla.rowCount()
            self.tabla.insertRow(fila)
            for col, valor in enumerate(e.como_lista()):
                self.tabla.setItem(fila, col, QTableWidgetItem(valor))

    def fila_seleccionada(self):
        if not self.tabla.selectedItems():
            return -1
        return self.tabla.currentRow()

    def marcar_errores(self, campos):
        for nombre, caja in self.cajas.items():
            hay_error = nombre in campos
            caja.setProperty("error", hay_error)
            caja.style().unpolish(caja)
            caja.style().polish(caja)
            # Resaltar visualmente combo, grupo de radios y checkbox si tienen error
            if nombre in ("estado_civil", "genero", "terminos"):
                if hay_error:
                    if nombre == "terminos":
                        caja.setStyleSheet("color: #C0392B; font-weight: bold;")
                    else:
                        caja.setStyleSheet("border: 2px solid #C0392B; border-radius: 6px; background: #FDF1F0;")
                else:
                    caja.setStyleSheet("")

    def mostrar_estado(self, mensaje, total=None):
        if total is None:
            total = self.tabla.rowCount()
        self.statusbar.showMessage(f"{mensaje}  ·  Total: {total} registros")

    def mostrar_aviso(self, titulo, texto):
        QMessageBox.warning(self, titulo, texto)

    def mostrar_info(self, titulo, texto):
        QMessageBox.information(self, titulo, texto)

    def confirmar(self, texto):
        respuesta = QMessageBox.question(
            self,
            "Confirmar eliminación",
            f"{texto}\n\nEsta acción no se puede deshacer.",
            QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No,
            QMessageBox.StandardButton.No,
        )
        return respuesta == QMessageBox.StandardButton.Yes

    def limpiar(self):
        self.txt_nombre.clear()
        self.txt_apellido.clear()
        self.txt_cedula.clear()
        self.txt_celular.clear()
        self.txt_direccion.clear()
        self.cmb_estado_civil.setCurrentIndex(0)

        for rb in (self.rb_masculino, self.rb_femenino):
            rb.setAutoExclusive(False)
            rb.setChecked(False)
            rb.setAutoExclusive(True)

        self.chk_terminos.setChecked(False)
        self.marcar_errores([])
        self.txt_nombre.setFocus()