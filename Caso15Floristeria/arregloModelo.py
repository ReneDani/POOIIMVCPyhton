class Arreglo:
    def __init__(self, codigo, nombre, precio, stock):
        self.codigo = int(codigo)
        self.nombre = str(nombre).strip()
        self.precio = float(precio)
        self.stock = int(stock)

    def a_linea(self):
        return f"{self.codigo},{self.nombre},{self.precio:.2f},{self.stock}"

    @staticmethod
    def desde_linea(linea):
        partes = linea.strip().split(",")
        return Arreglo(int(partes[0]), partes[1], float(partes[2]), int(partes[3]))

    def __str__(self):
        return f"{self.codigo:<6} | {self.nombre:<22} | ${self.precio:<8.2f} | {self.stock:<6}"