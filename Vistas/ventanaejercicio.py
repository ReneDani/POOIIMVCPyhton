import sys
from PyQt6.QtWidgets import (
    QApplication,
    QMainWindow,
    QWidget,
    QVBoxLayout,
    QHBoxLayout,
    QFormLayout,
    QLabel,
    QLineEdit,
    QTextEdit,
    QComboBox,
    QCheckBox,
    QRadioButton,
    QPushButton,
    QTableWidget,
    QTableWidgetItem,
    QMessageBox,
)

app = QApplication(sys.argv)
ventana = QMainWindow()
ventana.setWindowTitle("Cooperativa - Registro de Socios")
ventana.resize(750, 650)

contenedor = QWidget()
columna = QVBoxLayout()

lbl_titulo = QLabel("REGISTRO DE SOCIOS")
columna.addWidget(lbl_titulo)

txt_cedula = QLineEdit()
txt_cedula.setPlaceholderText("Ingrese la cédula")
txt_nombre = QLineEdit()
txt_nombre.setPlaceholderText("Ingrese el nombre")

txt_direccion = QTextEdit()
txt_direccion.setPlaceholderText("Ingrese la dirección")
txt_direccion.setMaximumHeight(60)

cmb_tipo = QComboBox()
cmb_tipo.addItems(["Ahorros", "Corriente"])

chk_terminos = QCheckBox("Acepto los términos y condiciones")

rb_masculino = QRadioButton("Masculino")
rb_femenino = QRadioButton("Femenino")
fila_genero = QHBoxLayout()
fila_genero.addWidget(rb_masculino)
fila_genero.addWidget(rb_femenino)

formulario = QFormLayout()
formulario.addRow("Cédula:", txt_cedula)
formulario.addRow("Nombre:", txt_nombre)
formulario.addRow("Dirección:", txt_direccion)
formulario.addRow("Tipo de cuenta:", cmb_tipo)
formulario.addRow("Género:", fila_genero)
columna.addLayout(formulario)
columna.addWidget(chk_terminos)

btn_guardar = QPushButton("Guardar socio")
btn_limpiar = QPushButton("Limpiar formulario")
fila_botones = QHBoxLayout()
fila_botones.addWidget(btn_guardar)
fila_botones.addWidget(btn_limpiar)
columna.addLayout(fila_botones)

tabla = QTableWidget(0, 5)
tabla.setHorizontalHeaderLabels(
    ["Cédula", "Nombre", "Tipo de cuenta", "Género", "Dirección"]
)
columna.addWidget(tabla)


def limpiar_formulario():
    txt_cedula.clear()
    txt_nombre.clear()
    txt_direccion.clear()
    cmb_tipo.setCurrentIndex(0)
    chk_terminos.setChecked(False)
    for rb in (rb_masculino, rb_femenino):
        rb.setAutoExclusive(False)
        rb.setChecked(False)
        rb.setAutoExclusive(True)


def guardar_socio():
    cedula = txt_cedula.text()
    nombre = txt_nombre.text()
    direccion = txt_direccion.toPlainText()
    tipo = cmb_tipo.currentText()
    genero = ""
    if rb_masculino.isChecked():
        genero = "Masculino"
    if rb_femenino.isChecked():
        genero = "Femenino"

    if cedula == "":
        QMessageBox.warning(ventana, "Advertencia", "Ingrese la cédula")
        return
    if nombre == "":
        QMessageBox.warning(ventana, "Advertencia", "Ingrese el nombre")
        return
    if genero == "":
        QMessageBox.warning(ventana, "Advertencia", "Seleccione el género")
        return
    if not chk_terminos.isChecked():
        QMessageBox.warning(ventana, "Advertencia", "Debe aceptar los términos")
        return

    fila = tabla.rowCount()
    tabla.insertRow(fila)
    tabla.setItem(fila, 0, QTableWidgetItem(cedula))
    tabla.setItem(fila, 1, QTableWidgetItem(nombre))
    tabla.setItem(fila, 2, QTableWidgetItem(tipo))
    tabla.setItem(fila, 3, QTableWidgetItem(genero))
    tabla.setItem(fila, 4, QTableWidgetItem(direccion))

    QMessageBox.information(ventana, "Correcto", "Socio registrado")
    limpiar_formulario()


btn_guardar.clicked.connect(guardar_socio)
btn_limpiar.clicked.connect(limpiar_formulario)

contenedor.setLayout(columna)
ventana.setCentralWidget(contenedor)

ventana.show()
sys.exit(app.exec())