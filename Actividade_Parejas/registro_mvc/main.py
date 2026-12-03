import sys
from pathlib import Path
from PyQt6.QtWidgets import QApplication
from controlador import ControladorRegistro
from modelo import RegistroEstudiantes
from vista import VentanaRegistro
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

    ruta_qss = CARPETA / "estilo.qss"
    if ruta_qss.exists():
        app.setStyleSheet(ruta_qss.read_text(encoding="utf-8"))

    registro = RegistroEstudiantes(CARPETA / "registros.csv")
    vista = VentanaRegistro()
    controlador = ControladorRegistro(vista, registro)

    vista.show()
    sys.exit(app.exec())


if __name__ == "__main__":
    main()