import sys
from PyQt6.QtWidgets import QApplication
from floristeriaModelo import Floristeria
from vistaFloristeriaGUI import VistaFloristeriaGUI
from controladorFloristeriaGUI import ControladorFloristeriaGUI


def main():
    app = QApplication(sys.argv)
    modelo = Floristeria()
    vista = VistaFloristeriaGUI()
    controlador = ControladorFloristeriaGUI(modelo, vista)
    vista.show()
    sys.exit(app.exec())


if __name__ == "__main__":
    main()