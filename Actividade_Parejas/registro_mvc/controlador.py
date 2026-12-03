from PyQt6.QtGui import QKeySequence, QShortcut
from modelo import Estudiante


class ControladorRegistro:
    def __init__(self, vista, registro):
        self.vista = vista
        self.registro = registro

        # Señales -> Slots
        self.vista.pushButton_2.clicked.connect(self.guardar)
        self.vista.pushButton.clicked.connect(self.vista.limpiar)
        self.vista.btn_eliminar.clicked.connect(self.eliminar)
        QShortcut(QKeySequence.StandardKey.Delete, self.vista.tabla, activated=self.eliminar)

        # Al iniciar: mostrar lo guardado en registros.csv
        self.vista.mostrar_estudiantes(self.registro.estudiantes)
        self.vista.mostrar_estado("Listo para registrar", len(self.registro.estudiantes))

    def guardar(self):
        estudiante = Estudiante(**self.vista.datos_formulario())
        errores = estudiante.validar()
        self.vista.marcar_errores([c for c, _ in errores])

        if errores:
            self.vista.mostrar_estado(errores[0][1], len(self.registro.estudiantes))
            return

        try:
            self.registro.agregar(estudiante)
        except ValueError as error:
            self.vista.marcar_errores(["cedula"])
            self.vista.mostrar_aviso("Cédula repetida", str(error))
            return

        self.vista.mostrar_estudiantes(self.registro.estudiantes)
        self.vista.tabla.scrollToBottom()
        self.vista.mostrar_info("Registro guardado", f"Se registró a {estudiante.nombre_completo()}.")
        self.vista.limpiar()
        self.vista.mostrar_estado(f"Guardado: {estudiante.nombre_completo()}", len(self.registro.estudiantes))

    def eliminar(self):
        indice = self.vista.fila_seleccionada()
        if indice < 0:
            self.vista.mostrar_estado("Seleccione una fila para eliminar", len(self.registro.estudiantes))
            return

        e = self.registro.estudiantes[indice]
        if not self.vista.confirmar(f"¿Eliminar a {e.nombre_completo()}?"):
            return

        eliminado = self.registro.eliminar(indice)
        self.vista.tabla.clearSelection()
        self.vista.mostrar_estudiantes(self.registro.estudiantes)
        self.vista.mostrar_estado(f"Eliminado: {eliminado.nombre_completo()}", len(self.registro.estudiantes))