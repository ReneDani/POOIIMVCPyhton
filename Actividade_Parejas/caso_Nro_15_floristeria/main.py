import sys
from pathlib import Path
from PyQt6.QtWidgets import QApplication
from Controlador.controlador import ControladorFloristeria
from Modelo.floristeria_modelo import Floristeria
from Vista.vista import VentanaFloristeria
from PyQt6.QtGui import QColor, QPalette

CARPETA = Path(__file__).parent


def main():
    app = QApplication(sys.argv)
    app.setStyle("Fusion")
        
            
    paleta_clara = QPalette()
    paleta_clara.setColor(QPalette.ColorRole.Window, QColor("#F4F6FB"))
    paleta_clara.setColor(QPalette.ColorRole.WindowText, QColor("#1F2433"))
    paleta_clara.setColor(QPalette.ColorRole.Base, QColor("#FFFFFF"))
    paleta_clara.setColor(QPalette.ColorRole.AlternateBase, QColor("#F7F9FD"))
    paleta_clara.setColor(QPalette.ColorRole.Text, QColor("#1F2433"))
    paleta_clara.setColor(QPalette.ColorRole.Button, QColor("#FFFFFF"))
    paleta_clara.setColor(QPalette.ColorRole.ButtonText, QColor("#1F2433"))
    app.setPalette(paleta_clara)
    ruta_qss = CARPETA / "Vista" / "estilo.qss"
    
    if ruta_qss.exists():
        app.setStyleSheet(ruta_qss.read_text(encoding="utf-8"))

    modelo = Floristeria(CARPETA)
    vista = VentanaFloristeria()
    controlador = ControladorFloristeria(vista, modelo)

    vista.show()
    sys.exit(app.exec())


if __name__ == "__main__":
    main()