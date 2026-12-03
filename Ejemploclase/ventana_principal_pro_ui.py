# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'ventana_principal_pro.ui'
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
from PySide6.QtWidgets import (QApplication, QFormLayout, QFrame, QHBoxLayout,
    QHeaderView, QLabel, QLineEdit, QMainWindow,
    QPushButton, QSizePolicy, QSpacerItem, QStatusBar,
    QTableWidget, QTableWidgetItem, QVBoxLayout, QWidget)

class Ui_MainWindow(object):
    def setupUi(self, MainWindow):
        if not MainWindow.objectName():
            MainWindow.setObjectName(u"MainWindow")
        MainWindow.resize(640, 680)
        self.centralwidget = QWidget(MainWindow)
        self.centralwidget.setObjectName(u"centralwidget")
        self.columna = QVBoxLayout(self.centralwidget)
        self.columna.setSpacing(16)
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
        self.formLayout.setVerticalSpacing(14)
        self.formLayout.setContentsMargins(24, 24, 24, 24)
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
        if (self.tabla.columnCount() < 3):
            self.tabla.setColumnCount(3)
        __qtablewidgetitem = QTableWidgetItem()
        self.tabla.setHorizontalHeaderItem(0, __qtablewidgetitem)
        __qtablewidgetitem1 = QTableWidgetItem()
        self.tabla.setHorizontalHeaderItem(1, __qtablewidgetitem1)
        __qtablewidgetitem2 = QTableWidgetItem()
        self.tabla.setHorizontalHeaderItem(2, __qtablewidgetitem2)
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
        self.pushButton.setText(QCoreApplication.translate("MainWindow", u"Limpiar", None))
        self.pushButton_2.setText(QCoreApplication.translate("MainWindow", u"Guardar", None))
        self.lbl_tabla.setText(QCoreApplication.translate("MainWindow", u"Estudiantes registrados", None))
        ___qtablewidgetitem = self.tabla.horizontalHeaderItem(0)
        ___qtablewidgetitem.setText(QCoreApplication.translate("MainWindow", u"Nombres", None))
        ___qtablewidgetitem1 = self.tabla.horizontalHeaderItem(1)
        ___qtablewidgetitem1.setText(QCoreApplication.translate("MainWindow", u"Apellidos", None))
        ___qtablewidgetitem2 = self.tabla.horizontalHeaderItem(2)
        ___qtablewidgetitem2.setText(QCoreApplication.translate("MainWindow", u"C\u00e9dula", None))
        self.btn_eliminar.setText(QCoreApplication.translate("MainWindow", u"Eliminar seleccionado", None))
    # retranslateUi

