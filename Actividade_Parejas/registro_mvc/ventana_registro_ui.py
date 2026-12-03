# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'ventana_registro.ui'
##
## Created by: Qt User Interface Compiler version 6.12.1
##
## WARNING! All changes made in this file will be lost when recompiling UI file!
################################################################################

from PySide6.QtCore import (QCoreApplication, QDate, QDateTime, QLocale,
    QMetaObject, QObject, QPoint, QRect,
    QSize, QTime, QUrl, Qt)
from PySide6.QtGui import (QBrush, QColor, QConicalGradient, QCursor,
    QFont, QFontDatabase, QGradient, QIcon,
    QImage, QKeySequence, QLinearGradient, QPainter,
    QPalette, QPixmap, QRadialGradient, QTransform)
from PySide6.QtWidgets import (QApplication, QCheckBox, QComboBox, QFormLayout,
    QFrame, QHBoxLayout, QHeaderView, QLabel,
    QLineEdit, QMainWindow, QPushButton, QRadioButton,
    QSizePolicy, QSpacerItem, QStatusBar, QTableWidget,
    QTableWidgetItem, QVBoxLayout, QWidget)

class Ui_MainWindow(object):
    def setupUi(self, MainWindow):
        if not MainWindow.objectName():
            MainWindow.setObjectName(u"MainWindow")
        MainWindow.resize(760, 740)
        self.centralwidget = QWidget(MainWindow)
        self.centralwidget.setObjectName(u"centralwidget")
        self.columna = QVBoxLayout(self.centralwidget)
        self.columna.setSpacing(14)
        self.columna.setObjectName(u"columna")
        self.columna.setContentsMargins(28, 20, 28, 20)
        self.cabecera = QHBoxLayout()
        self.cabecera.setSpacing(16)
        self.cabecera.setObjectName(u"cabecera")
        self.label_5 = QLabel(self.centralwidget)
        self.label_5.setObjectName(u"label_5")

        self.cabecera.addWidget(self.label_5)

        self.titulos = QVBoxLayout()
        self.titulos.setSpacing(2)
        self.titulos.setObjectName(u"titulos")
        self.label = QLabel(self.centralwidget)
        self.label.setObjectName(u"label")

        self.titulos.addWidget(self.label)

        self.lbl_subtitulo = QLabel(self.centralwidget)
        self.lbl_subtitulo.setObjectName(u"lbl_subtitulo")

        self.titulos.addWidget(self.lbl_subtitulo)


        self.cabecera.addLayout(self.titulos)

        self.espacio = QSpacerItem(20, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.cabecera.addItem(self.espacio)


        self.columna.addLayout(self.cabecera)

        self.tarjeta = QFrame(self.centralwidget)
        self.tarjeta.setObjectName(u"tarjeta")
        self.formLayout = QFormLayout(self.tarjeta)
        self.formLayout.setObjectName(u"formLayout")
        self.formLayout.setHorizontalSpacing(16)
        self.formLayout.setVerticalSpacing(12)
        self.formLayout.setContentsMargins(24, 20, 24, 20)
        self.label_2 = QLabel(self.tarjeta)
        self.label_2.setObjectName(u"label_2")

        self.formLayout.setWidget(0, QFormLayout.ItemRole.LabelRole, self.label_2)

        self.txt_nombre = QLineEdit(self.tarjeta)
        self.txt_nombre.setObjectName(u"txt_nombre")

        self.formLayout.setWidget(0, QFormLayout.ItemRole.FieldRole, self.txt_nombre)

        self.label_3 = QLabel(self.tarjeta)
        self.label_3.setObjectName(u"label_3")

        self.formLayout.setWidget(1, QFormLayout.ItemRole.LabelRole, self.label_3)

        self.txt_apellido = QLineEdit(self.tarjeta)
        self.txt_apellido.setObjectName(u"txt_apellido")

        self.formLayout.setWidget(1, QFormLayout.ItemRole.FieldRole, self.txt_apellido)

        self.label_4 = QLabel(self.tarjeta)
        self.label_4.setObjectName(u"label_4")

        self.formLayout.setWidget(2, QFormLayout.ItemRole.LabelRole, self.label_4)

        self.txt_cedula = QLineEdit(self.tarjeta)
        self.txt_cedula.setObjectName(u"txt_cedula")

        self.formLayout.setWidget(2, QFormLayout.ItemRole.FieldRole, self.txt_cedula)

        self.label_6 = QLabel(self.tarjeta)
        self.label_6.setObjectName(u"label_6")

        self.formLayout.setWidget(3, QFormLayout.ItemRole.LabelRole, self.label_6)

        self.txt_celular = QLineEdit(self.tarjeta)
        self.txt_celular.setObjectName(u"txt_celular")

        self.formLayout.setWidget(3, QFormLayout.ItemRole.FieldRole, self.txt_celular)

        self.label_7 = QLabel(self.tarjeta)
        self.label_7.setObjectName(u"label_7")

        self.formLayout.setWidget(4, QFormLayout.ItemRole.LabelRole, self.label_7)

        self.txt_direccion = QLineEdit(self.tarjeta)
        self.txt_direccion.setObjectName(u"txt_direccion")

        self.formLayout.setWidget(4, QFormLayout.ItemRole.FieldRole, self.txt_direccion)

        self.label_8 = QLabel(self.tarjeta)
        self.label_8.setObjectName(u"label_8")

        self.formLayout.setWidget(5, QFormLayout.ItemRole.LabelRole, self.label_8)

        self.cmb_estado_civil = QComboBox(self.tarjeta)
        self.cmb_estado_civil.setObjectName(u"cmb_estado_civil")

        self.formLayout.setWidget(5, QFormLayout.ItemRole.FieldRole, self.cmb_estado_civil)

        self.label_9 = QLabel(self.tarjeta)
        self.label_9.setObjectName(u"label_9")

        self.formLayout.setWidget(6, QFormLayout.ItemRole.LabelRole, self.label_9)

        self.grupo_genero = QFrame(self.tarjeta)
        self.grupo_genero.setObjectName(u"grupo_genero")
        self.horizontalLayout_genero = QHBoxLayout(self.grupo_genero)
        self.horizontalLayout_genero.setObjectName(u"horizontalLayout_genero")
        self.horizontalLayout_genero.setContentsMargins(6, 4, 6, 4)
        self.rb_masculino = QRadioButton(self.grupo_genero)
        self.rb_masculino.setObjectName(u"rb_masculino")

        self.horizontalLayout_genero.addWidget(self.rb_masculino)

        self.rb_femenino = QRadioButton(self.grupo_genero)
        self.rb_femenino.setObjectName(u"rb_femenino")

        self.horizontalLayout_genero.addWidget(self.rb_femenino)

        self.espacio_gen = QSpacerItem(20, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout_genero.addItem(self.espacio_gen)


        self.formLayout.setWidget(6, QFormLayout.ItemRole.FieldRole, self.grupo_genero)

        self.chk_terminos = QCheckBox(self.tarjeta)
        self.chk_terminos.setObjectName(u"chk_terminos")

        self.formLayout.setWidget(7, QFormLayout.ItemRole.FieldRole, self.chk_terminos)


        self.columna.addWidget(self.tarjeta)

        self.botones = QHBoxLayout()
        self.botones.setSpacing(12)
        self.botones.setObjectName(u"botones")
        self.espacio2 = QSpacerItem(20, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.botones.addItem(self.espacio2)

        self.pushButton = QPushButton(self.centralwidget)
        self.pushButton.setObjectName(u"pushButton")

        self.botones.addWidget(self.pushButton)

        self.pushButton_2 = QPushButton(self.centralwidget)
        self.pushButton_2.setObjectName(u"pushButton_2")

        self.botones.addWidget(self.pushButton_2)


        self.columna.addLayout(self.botones)

        self.lbl_tabla = QLabel(self.centralwidget)
        self.lbl_tabla.setObjectName(u"lbl_tabla")

        self.columna.addWidget(self.lbl_tabla)

        self.tabla = QTableWidget(self.centralwidget)
        if (self.tabla.columnCount() < 7):
            self.tabla.setColumnCount(7)
        __qtablewidgetitem = QTableWidgetItem()
        self.tabla.setHorizontalHeaderItem(0, __qtablewidgetitem)
        __qtablewidgetitem1 = QTableWidgetItem()
        self.tabla.setHorizontalHeaderItem(1, __qtablewidgetitem1)
        __qtablewidgetitem2 = QTableWidgetItem()
        self.tabla.setHorizontalHeaderItem(2, __qtablewidgetitem2)
        __qtablewidgetitem3 = QTableWidgetItem()
        self.tabla.setHorizontalHeaderItem(3, __qtablewidgetitem3)
        __qtablewidgetitem4 = QTableWidgetItem()
        self.tabla.setHorizontalHeaderItem(4, __qtablewidgetitem4)
        __qtablewidgetitem5 = QTableWidgetItem()
        self.tabla.setHorizontalHeaderItem(5, __qtablewidgetitem5)
        __qtablewidgetitem6 = QTableWidgetItem()
        self.tabla.setHorizontalHeaderItem(6, __qtablewidgetitem6)
        self.tabla.setObjectName(u"tabla")

        self.columna.addWidget(self.tabla)

        self.acciones_tabla = QHBoxLayout()
        self.acciones_tabla.setObjectName(u"acciones_tabla")
        self.espacio4 = QSpacerItem(20, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.acciones_tabla.addItem(self.espacio4)

        self.btn_eliminar = QPushButton(self.centralwidget)
        self.btn_eliminar.setObjectName(u"btn_eliminar")

        self.acciones_tabla.addWidget(self.btn_eliminar)


        self.columna.addLayout(self.acciones_tabla)

        MainWindow.setCentralWidget(self.centralwidget)
        self.statusbar = QStatusBar(MainWindow)
        self.statusbar.setObjectName(u"statusbar")
        MainWindow.setStatusBar(self.statusbar)

        self.retranslateUi(MainWindow)

        QMetaObject.connectSlotsByName(MainWindow)
    # setupUi

    def retranslateUi(self, MainWindow):
        MainWindow.setWindowTitle(QCoreApplication.translate("MainWindow", u"TEC Azuay - Sistema de Registro", None))
        self.label_5.setText("")
        self.label.setText(QCoreApplication.translate("MainWindow", u"Sistema de Registro", None))
        self.lbl_subtitulo.setText(QCoreApplication.translate("MainWindow", u"Ingrese los datos del estudiante", None))
        self.label_2.setText(QCoreApplication.translate("MainWindow", u"Nombres:", None))
        self.label_3.setText(QCoreApplication.translate("MainWindow", u"Apellidos:", None))
        self.label_4.setText(QCoreApplication.translate("MainWindow", u"C\u00e9dula:", None))
        self.label_6.setText(QCoreApplication.translate("MainWindow", u"Celular:", None))
        self.label_7.setText(QCoreApplication.translate("MainWindow", u"Direcci\u00f3n:", None))
        self.label_8.setText(QCoreApplication.translate("MainWindow", u"Estado civil:", None))
        self.label_9.setText(QCoreApplication.translate("MainWindow", u"G\u00e9nero:", None))
        self.rb_masculino.setText(QCoreApplication.translate("MainWindow", u"Masculino", None))
        self.rb_femenino.setText(QCoreApplication.translate("MainWindow", u"Femenino", None))
        self.chk_terminos.setText(QCoreApplication.translate("MainWindow", u"Acepto los t\u00e9rminos y condiciones", None))
        self.pushButton.setText(QCoreApplication.translate("MainWindow", u"Limpiar", None))
        self.pushButton_2.setText(QCoreApplication.translate("MainWindow", u"Guardar", None))
        self.lbl_tabla.setText(QCoreApplication.translate("MainWindow", u"Estudiantes registrados", None))
        ___qtablewidgetitem = self.tabla.horizontalHeaderItem(0)
        ___qtablewidgetitem.setText(QCoreApplication.translate("MainWindow", u"Nombres", None))
        ___qtablewidgetitem1 = self.tabla.horizontalHeaderItem(1)
        ___qtablewidgetitem1.setText(QCoreApplication.translate("MainWindow", u"Apellidos", None))
        ___qtablewidgetitem2 = self.tabla.horizontalHeaderItem(2)
        ___qtablewidgetitem2.setText(QCoreApplication.translate("MainWindow", u"C\u00e9dula", None))
        ___qtablewidgetitem3 = self.tabla.horizontalHeaderItem(3)
        ___qtablewidgetitem3.setText(QCoreApplication.translate("MainWindow", u"Celular", None))
        ___qtablewidgetitem4 = self.tabla.horizontalHeaderItem(4)
        ___qtablewidgetitem4.setText(QCoreApplication.translate("MainWindow", u"Direcci\u00f3n", None))
        ___qtablewidgetitem5 = self.tabla.horizontalHeaderItem(5)
        ___qtablewidgetitem5.setText(QCoreApplication.translate("MainWindow", u"Estado civil", None))
        ___qtablewidgetitem6 = self.tabla.horizontalHeaderItem(6)
        ___qtablewidgetitem6.setText(QCoreApplication.translate("MainWindow", u"G\u00e9nero", None))
        self.btn_eliminar.setText(QCoreApplication.translate("MainWindow", u"Eliminar seleccionado", None))
    # retranslateUi

