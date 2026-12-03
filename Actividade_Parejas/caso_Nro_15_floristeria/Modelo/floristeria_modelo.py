from datetime import datetime
from pathlib import Path
from Modelo.arreglo_modelo import Arreglo
from Modelo.pedido_modelo import Pedido


class Floristeria:
    def __init__(self, carpeta_datos):
        carpeta = Path(carpeta_datos)
        self.archivo_arreglos = carpeta / "arreglos.txt"
        self.archivo_pedidos = carpeta / "pedidos.txt"
        self.arreglos = []
        self.pedidos = []
        self.cargar()

    def cargar(self):
        if self.archivo_arreglos.exists():
            lineas = self.archivo_arreglos.read_text(encoding="utf-8").splitlines()
            self.arreglos = [Arreglo.desde_linea(l) for l in lineas if l.strip()]
        else:
            self.arreglos = [
                Arreglo(1, "Ramo de rosas", 18.00, 10),
                Arreglo(2, "Girasoles", 12.00, 8),
                Arreglo(3, "Orquídea en maceta", 25.00, 5),
            ]
            self.guardar_archivo()

        if self.archivo_pedidos.exists():
            lineas = self.archivo_pedidos.read_text(encoding="utf-8").splitlines()
            self.pedidos = [Pedido.desde_linea(l) for l in lineas if l.strip()]
        else:
            self.pedidos = []

    def guardar_archivo(self):
        self.archivo_arreglos.write_text(
            "\n".join(a.a_linea() for a in self.arreglos) + ("\n" if self.arreglos else ""),
            encoding="utf-8",
        )
        self.archivo_pedidos.write_text(
            "\n".join(p.a_linea() for p in self.pedidos) + ("\n" if self.pedidos else ""),
            encoding="utf-8",
        )

    def validar_arreglo(self, nombre, precio_txt, stock_txt):
        """Devuelve lista de parejas (campo, mensaje), igual que en la diapositiva 9."""
        errores = []
        nombre = nombre.strip()
        if nombre == "":
            errores.append(("nombre", "Ingrese el nombre del arreglo"))
        elif "," in nombre:
            errores.append(("nombre", "El nombre no puede contener comas"))

        try:
            precio = float(precio_txt)
            if precio <= 0:
                errores.append(("precio", "El precio debe ser mayor que 0"))
        except ValueError:
            errores.append(("precio", "El precio debe ser un número válido"))

        try:
            stock = int(stock_txt)
            if stock <= 0:
                errores.append(("stock", "El stock debe ser mayor que 0"))
        except ValueError:
            errores.append(("stock", "El stock debe ser un número entero"))

        return errores

    def registrar_arreglo(self, nombre, precio, stock):
        nombre = nombre.strip()
        if not nombre or "," in nombre:
            raise ValueError("Nombre obligatorio y sin comas.")
        if precio <= 0 or stock <= 0:
            raise ValueError("Precio y stock deben ser mayores que 0.")

        nuevo_codigo = max((a.codigo for a in self.arreglos), default=0) + 1
        nuevo = Arreglo(nuevo_codigo, nombre, precio, stock)
        self.arreglos.append(nuevo)
        self.guardar_archivo()
        return nuevo

    def buscar_por_codigo(self, codigo):
        return next((a for a in self.arreglos if a.codigo == codigo), None)

    def buscar(self, texto):
        t = texto.strip().lower()
        return [a for a in self.arreglos if t in a.nombre.lower()]

    def registrar_pedido(self, codigo_arreglo, cantidad, domicilio):
        arr = self.buscar_por_codigo(codigo_arreglo)
        if arr is None:
            raise ValueError("No existe ese código de arreglo.")
        if cantidad <= 0:
            raise ValueError("La cantidad debe ser mayor que 0.")
        if cantidad > arr.stock:
            raise ValueError(f"Solo hay {arr.stock} arreglos disponibles.")

        dom_norm = "si" if domicilio else "no"
        recargo = 3.00 if dom_norm == "si" else 0.00
        total = (arr.precio * cantidad) + recargo

        arr.stock -= cantidad
        numero = max((p.numero for p in self.pedidos), default=0) + 1
        fecha = datetime.now().strftime("%Y-%m-%d %H:%M")
        pedido = Pedido(numero, arr.codigo, cantidad, dom_norm, total, fecha, "ACTIVO")
        self.pedidos.append(pedido)
        self.guardar_archivo()
        return pedido, arr.stock

    def anular(self, indice_pedido):
        pedido = self.pedidos[indice_pedido]
        if pedido.estado != "ACTIVO":
            raise ValueError("Ese pedido ya está anulado.")

        pedido.estado = "ANULADO"
        arr = self.buscar_por_codigo(pedido.codigo_arreglo)
        if arr is not None:
            arr.stock += pedido.cantidad
        self.guardar_archivo()
        return pedido

    def reporte(self):
        activos = [p for p in self.pedidos if p.estado == "ACTIVO"]
        anuladas = [p for p in self.pedidos if p.estado == "ANULADO"]
        total_vendido = sum(p.total for p in activos)
        stock_total = sum(a.stock for a in self.arreglos)
        stock_bajo = [a for a in self.arreglos if a.stock < 5]

        bajos_txt = (
            "\n".join(f"  - [{a.codigo}] {a.nombre} (Stock: {a.stock})" for a in stock_bajo)
            or "  Ninguno"
        )
        return (
            f"Arreglos registrados : {len(self.arreglos)}\n"
            f"Unidades en stock    : {stock_total}\n"
            f"Pedidos activos      : {len(activos)}\n"
            f"Pedidos anulados     : {len(anuladas)}\n"
            f"Total vendido        : ${total_vendido:.2f}\n\n"
            f"Arreglos con stock menor a 5:\n{bajos_txt}"
        )