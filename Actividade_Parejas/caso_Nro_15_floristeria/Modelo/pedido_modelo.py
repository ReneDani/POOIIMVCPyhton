class Pedido:
    def __init__(self, numero, codigo_arreglo, cantidad, domicilio, total, fecha, estado="ACTIVO"):
        self.numero = int(numero)
        self.codigo_arreglo = int(codigo_arreglo)
        self.cantidad = int(cantidad)
        self.domicilio = str(domicilio).strip().lower()
        self.total = float(total)
        self.fecha = str(fecha).strip()
        self.estado = str(estado).strip().upper()

    def como_lista(self):
        return [
            str(self.numero),
            str(self.codigo_arreglo),
            str(self.cantidad),
            self.domicilio,
            f"{self.total:.2f}",
            self.fecha,
            self.estado,
        ]

    def a_linea(self):
        return (
            f"{self.numero},{self.codigo_arreglo},{self.cantidad},"
            f"{self.domicilio},{self.total:.2f},{self.fecha},{self.estado}"
        )

    @staticmethod
    def desde_linea(linea):
        p = linea.strip().split(",")
        return Pedido(int(p[0]), int(p[1]), int(p[2]), p[3], float(p[4]), p[5], p[6])