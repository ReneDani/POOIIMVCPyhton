class Pedido:
    def __init__(self, numero, codigo_arreglo, cantidad, domicilio, total, fecha, estado="ACTIVO"):
        self.numero = int(numero)
        self.codigo_arreglo = int(codigo_arreglo)
        self.cantidad = int(cantidad)
        self.domicilio = str(domicilio).strip().lower()  # "si" o "no"
        self.total = float(total)
        self.fecha = str(fecha).strip()
        self.estado = str(estado).strip().upper()

    def a_linea(self):
        return (
            f"{self.numero},{self.codigo_arreglo},{self.cantidad},"
            f"{self.domicilio},{self.total:.2f},{self.fecha},{self.estado}"
        )

    @staticmethod
    def desde_linea(linea):
        p = linea.strip().split(",")
        return Pedido(int(p[0]), int(p[1]), int(p[2]), p[3], float(p[4]), p[5], p[6])

    def __str__(self):
        return (
            f"{self.numero:<6} | {self.codigo_arreglo:<8} | {self.cantidad:<6} | "
            f"{self.domicilio:<9} | ${self.total:<8.2f} | {self.fecha:<16} | {self.estado:<8}"
        )