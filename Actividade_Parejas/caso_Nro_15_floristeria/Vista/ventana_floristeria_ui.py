# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'ventana_floristeria.ui'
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
from PySide6.QtWidgets import (QApplication, QCheckBox, QFormLayout, QFrame,
    QHBoxLayout, QHeaderView, QLabel, QLineEdit,
    QMainWindow, QPushButton, QSizePolicy, QSpacerItem,
    QStatusBar, QTableWidget, QTableWidgetItem, QVBoxLayout,
    QWidget)

class Ui_MainWindow(object):
    def setupUi(self, MainWindow):
        if not MainWindow.objectName():
            MainWindow.setObjectName(u"MainWindow")
        MainWindow.resize(820, 720)
        self.centralwidget = QWidget(MainWindow)
        self.centralwidget.setObjectName(u"centralwidget")
        self.columna = QVBoxLayout(self.centralwidget)
        self.columna.setSpacing(14)
        self.columna.setObjectName(u"columna")
        self.columna.setContentsMargins(24, 18, 24, 18)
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
        self.formLayout.setContentsMargins(20, 18, 20, 18)
        self.lbl_nom = QLabel(self.tarjeta)
        self.lbl_nom.setObjectName(u"lbl_nom")

        self.formLayout.setWidget(0, QFormLayout.ItemRole.LabelRole, self.lbl_nom)

        self.txt_nombre = QLineEdit(self.tarjeta)
        self.txt_nombre.setObjectName(u"txt_nombre")

        self.formLayout.setWidget(0, QFormLayout.ItemRole.FieldRole, self.txt_nombre)

        self.lbl_pre = QLabel(self.tarjeta)
        self.lbl_pre.setObjectName(u"lbl_pre")

        self.formLayout.setWidget(1, QFormLayout.ItemRole.LabelRole, self.lbl_pre)

        self.txt_precio = QLineEdit(self.tarjeta)
        self.txt_precio.setObjectName(u"txt_precio")

        self.formLayout.setWidget(1, QFormLayout.ItemRole.FieldRole, self.txt_precio)

        self.lbl_stk = QLabel(self.tarjeta)
        self.lbl_stk.setObjectName(u"lbl_stk")

        self.formLayout.setWidget(2, QFormLayout.ItemRole.LabelRole, self.lbl_stk)

        self.txt_stock = QLineEdit(self.tarjeta)
        self.txt_stock.setObjectName(u"txt_stock")

        self.formLayout.setWidget(2, QFormLayout.ItemRole.FieldRole, self.txt_stock)


        self.columna.addWidget(self.tarjeta)

        self.botones = QHBoxLayout()
        self.botones.setSpacing(12)
        self.botones.setObjectName(u"botones")
        self.txt_buscar = QLineEdit(self.centralwidget)
        self.txt_buscar.setObjectName(u"txt_buscar")

        self.botones.addWidget(self.txt_buscar)

        self.btn_buscar = QPushButton(self.centralwidget)
        self.btn_buscar.setObjectName(u"btn_buscar")

        self.botones.addWidget(self.btn_buscar)

        self.btn_todos = QPushButton(self.centralwidget)
        self.btn_todos.setObjectName(u"btn_todos")

        self.botones.addWidget(self.btn_todos)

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
        if (self.tabla.columnCount() < 4):
            self.tabla.setColumnCount(4)
        __qtablewidgetitem = QTableWidgetItem()
        self.tabla.setHorizontalHeaderItem(0, __qtablewidgetitem)
        __qtablewidgetitem1 = QTableWidgetItem()
        self.tabla.setHorizontalHeaderItem(1, __qtablewidgetitem1)
        __qtablewidgetitem2 = QTableWidgetItem()
        self.tabla.setHorizontalHeaderItem(2, __qtablewidgetitem2)
        __qtablewidgetitem3 = QTableWidgetItem()
        self.tabla.setHorizontalHeaderItem(3, __qtablewidgetitem3)
        self.tabla.setObjectName(u"tabla")

        self.columna.addWidget(self.tabla)

        self.acciones_tabla = QHBoxLayout()
        self.acciones_tabla.setSpacing(10)
        self.acciones_tabla.setObjectName(u"acciones_tabla")
        self.lbl_cant = QLabel(self.centralwidget)
        self.lbl_cant.setObjectName(u"lbl_cant")

        self.acciones_tabla.addWidget(self.lbl_cant)

        self.txt_cantidad = QLineEdit(self.centralwidget)
        self.txt_cantidad.setObjectName(u"txt_cantidad")

        self.acciones_tabla.addWidget(self.txt_cantidad)

        self.chk_domicilio = QCheckBox(self.centralwidget)
        self.chk_domicilio.setObjectName(u"chk_domicilio")

        self.acciones_tabla.addWidget(self.chk_domicilio)

        self.btn_pedir = QPushButton(self.centralwidget)
        self.btn_pedir.setObjectName(u"btn_pedir")

        self.acciones_tabla.addWidget(self.btn_pedir)

        self.espacio4 = QSpacerItem(20, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.acciones_tabla.addItem(self.espacio4)

        self.btn_reporte = QPushButton(self.centralwidget)
        self.btn_reporte.setObjectName(u"btn_reporte")

        self.acciones_tabla.addWidget(self.btn_reporte)

        self.btn_eliminar = QPushButton(self.centralwidget)
        self.btn_eliminar.setObjectName(u"btn_eliminar")

        self.acciones_tabla.addWidget(self.btn_eliminar)


        self.columna.addLayout(self.acciones_tabla)

        self.tabla_pedidos = QTableWidget(self.centralwidget)
        if (self.tabla_pedidos.columnCount() < 7):
            self.tabla_pedidos.setColumnCount(7)
        __qtablewidgetitem4 = QTableWidgetItem()
        self.tabla_pedidos.setHorizontalHeaderItem(0, __qtablewidgetitem4)
        __qtablewidgetitem5 = QTableWidgetItem()
        self.tabla_pedidos.setHorizontalHeaderItem(1, __qtablewidgetitem5)
        __qtablewidgetitem6 = QTableWidgetItem()
        self.tabla_pedidos.setHorizontalHeaderItem(2, __qtablewidgetitem6)
        __qtablewidgetitem7 = QTableWidgetItem()
        self.tabla_pedidos.setHorizontalHeaderItem(3, __qtablewidgetitem7)
        __qtablewidgetitem8 = QTableWidgetItem()
        self.tabla_pedidos.setHorizontalHeaderItem(4, __qtablewidgetitem8)
        __qtablewidgetitem9 = QTableWidgetItem()
        self.tabla_pedidos.setHorizontalHeaderItem(5, __qtablewidgetitem9)
        __qtablewidgetitem10 = QTableWidgetItem()
        self.tabla_pedidos.setHorizontalHeaderItem(6, __qtablewidgetitem10)
        self.tabla_pedidos.setObjectName(u"tabla_pedidos")

        self.columna.addWidget(self.tabla_pedidos)

        MainWindow.setCentralWidget(self.centralwidget)
        self.statusbar = QStatusBar(MainWindow)
        self.statusbar.setObjectName(u"statusbar")
        MainWindow.setStatusBar(self.statusbar)

        self.retranslateUi(MainWindow)

        QMetaObject.connectSlotsByName(MainWindow)
    # setupUi

    def retranslateUi(self, MainWindow):
        MainWindow.setWindowTitle(QCoreApplication.translate("MainWindow", u"TEC Azuay - Florister\u00eda Las Flores (MVC)", None))
        self.label_5.setText("")
        self.label.setText(QCoreApplication.translate("MainWindow", u"Florister\u00eda Las Flores", None))
        self.lbl_subtitulo.setText(QCoreApplication.translate("MainWindow", u"Gestione el inventario de arreglos florales y los pedidos a domicilio", None))
        self.lbl_nom.setText(QCoreApplication.translate("MainWindow", u"Nombre del arreglo:", None))
        self.lbl_pre.setText(QCoreApplication.translate("MainWindow", u"Precio ($):", None))
        self.lbl_stk.setText(QCoreApplication.translate("MainWindow", u"Stock inicial:", None))
        self.btn_buscar.setText(QCoreApplication.translate("MainWindow", u"Buscar", None))
        self.btn_todos.setText(QCoreApplication.translate("MainWindow", u"Ver todos", None))
        self.pushButton.setText(QCoreApplication.translate("MainWindow", u"Limpiar", None))
        self.pushButton_2.setText(QCoreApplication.translate("MainWindow", u"Guardar arreglo", None))
        self.lbl_tabla.setText(QCoreApplication.translate("MainWindow", u"Arreglos registrados (seleccione una fila para realizar un pedido)", None))
        ___qtablewidgetitem = self.tabla.horizontalHeaderItem(0)
        ___qtablewidgetitem.setText(QCoreApplication.translate("MainWindow", u"C\u00f3digo", None))
        ___qtablewidgetitem1 = self.tabla.horizontalHeaderItem(1)
        ___qtablewidgetitem1.setText(QCoreApplication.translate("MainWindow", u"Nombre", None))
        ___qtablewidgetitem2 = self.tabla.horizontalHeaderItem(2)
        ___qtablewidgetitem2.setText(QCoreApplication.translate("MainWindow", u"Precio ($)", None))
        ___qtablewidgetitem3 = self.tabla.horizontalHeaderItem(3)
        ___qtablewidgetitem3.setText(QCoreApplication.translate("MainWindow", u"Stock", None))
        self.lbl_cant.setText(QCoreApplication.translate("MainWindow", u"Cantidad:", None))
        self.chk_domicilio.setText(QCoreApplication.translate("MainWindow", u"Entrega a domicilio (+$3.00)", None))
        self.btn_pedir.setText(QCoreApplication.translate("MainWindow", u"Registrar pedido", None))
        self.btn_reporte.setText(QCoreApplication.translate("MainWindow", u"Reporte general", None))
        self.btn_eliminar.setText(QCoreApplication.translate("MainWindow", u"Anular pedido", None))
        ___qtablewidgetitem4 = self.tabla_pedidos.horizontalHeaderItem(0)
        ___qtablewidgetitem4.setText(QCoreApplication.translate("MainWindow", u"N.\u00ba", None))
        ___qtablewidgetitem5 = self.tabla_pedidos.horizontalHeaderItem(1)
        ___qtablewidgetitem5.setText(QCoreApplication.translate("MainWindow", u"C\u00f3d. Arreglo", None))
        ___qtablewidgetitem6 = self.tabla_pedidos.horizontalHeaderItem(2)
        ___qtablewidgetitem6.setText(QCoreApplication.translate("MainWindow", u"Cantidad", None))
        ___qtablewidgetitem7 = self.tabla_pedidos.horizontalHeaderItem(3)
        ___qtablewidgetitem7.setText(QCoreApplication.translate("MainWindow", u"Domicilio", None))
        ___qtablewidgetitem8 = self.tabla_pedidos.horizontalHeaderItem(4)
        ___qtablewidgetitem8.setText(QCoreApplication.translate("MainWindow", u"Total ($)", None))
        ___qtablewidgetitem9 = self.tabla_pedidos.horizontalHeaderItem(5)
        ___qtablewidgetitem9.setText(QCoreApplication.translate("MainWindow", u"Fecha", None))
        ___qtablewidgetitem10 = self.tabla_pedidos.horizontalHeaderItem(6)
        ___qtablewidgetitem10.setText(QCoreApplication.translate("MainWindow", u"Estado", None))
    # retranslateUi

