class Arreglo:
    def __init__(self, codigo, nombre, precio, stock):
        self.codigo = int(codigo)
        self.nombre = str(nombre).strip()
        self.precio = float(precio)
        self.stock = int(stock)

    def como_lista(self):
        return [str(self.codigo), self.nombre, f"{self.precio:.2f}", str(self.stock)]

    def a_linea(self):
        return f"{self.codigo},{self.nombre},{self.precio:.2f},{self.stock}"

    @staticmethod
    def desde_linea(linea):
        p = linea.strip().split(",")
        return Arreglo(int(p[0]), p[1], float(p[2]), int(p[3]))