import os
from datetime import datetime
from arregloModelo import Arreglo
from pedidoModelo import Pedido


class Floristeria:
    def __init__(self, archivo_arreglos="arreglos.txt", archivo_pedidos="pedidos.txt"):
        self.archivo_arreglos = archivo_arreglos
        self.archivo_pedidos = archivo_pedidos
        self.arreglos = []
        self.pedidos = []
        self.cargar()

    def cargar(self):
        if os.path.exists(self.archivo_arreglos):
            with open(self.archivo_arreglos, "r", encoding="utf-8") as f:
                self.arreglos = [Arreglo.desde_linea(linea) for linea in f if linea.strip()]
        else:
            self.arreglos = [
                Arreglo(1, "Ramo de rosas", 18.00, 10),
                Arreglo(2, "Girasoles", 12.00, 8),
                Arreglo(3, "Orquídea en maceta", 25.00, 5),
            ]

        if os.path.exists(self.archivo_pedidos):
            with open(self.archivo_pedidos, "r", encoding="utf-8") as f:
                self.pedidos = [Pedido.desde_linea(linea) for linea in f if linea.strip()]
        else:
            self.pedidos = []

    def guardar(self):
        with open(self.archivo_arreglos, "w", encoding="utf-8") as f:
            for arr in self.arreglos:
                f.write(arr.a_linea() + "\n")

        with open(self.archivo_pedidos, "w", encoding="utf-8") as f:
            for ped in self.pedidos:
                f.write(ped.a_linea() + "\n")

    def registrar_arreglo(self, nombre, precio, stock):
        nombre = str(nombre).strip()
        if not nombre:
            raise ValueError("Error: el nombre es obligatorio.")
        if "," in nombre:
            raise ValueError("Error: el nombre no puede contener comas.")
        if precio <= 0:
            raise ValueError("Error: el precio debe ser mayor que 0.")
        if stock <= 0:
            raise ValueError("Error: la cantidad debe ser mayor que 0.")

        nuevo_codigo = max((a.codigo for a in self.arreglos), default=0) + 1
        nuevo = Arreglo(nuevo_codigo, nombre, precio, stock)
        self.arreglos.append(nuevo)
        return nuevo

    def buscar_por_codigo(self, codigo):
        for arr in self.arreglos:
            if arr.codigo == codigo:
                return arr
        return None

    def buscar(self, texto):
        texto = str(texto).strip().lower()
        return [arr for arr in self.arreglos if texto in arr.nombre.lower()]

    def registrar_pedido(self, codigo_arreglo, cantidad, domicilio):
        arr = self.buscar_por_codigo(codigo_arreglo)
        if arr is None:
            raise ValueError("Error: no existe ese código.")
        if cantidad <= 0:
            raise ValueError("Error: la cantidad debe ser mayor que 0.")
        if cantidad > arr.stock:
            raise ValueError(f"Error: solo hay {arr.stock} arreglos.")

        dom = str(domicilio).strip().lower()
        if dom in ("si", "sí", "s"):
            dom_norm = "si"
            recargo = 3.00
        elif dom in ("no", "n"):
            dom_norm = "no"
            recargo = 0.00
        else:
            raise ValueError("Error: domicilio debe ser 'si' o 'no'.")

        total = (arr.precio * cantidad) + recargo
        arr.stock -= cantidad

        numero = max((p.numero for p in self.pedidos), default=0) + 1
        fecha = datetime.now().strftime("%Y-%m-%d %H:%M")
        pedido = Pedido(numero, arr.codigo, cantidad, dom_norm, total, fecha, "ACTIVO")
        self.pedidos.append(pedido)
        return pedido, arr.stock

    def anular(self, numero_pedido):
        pedido = next((p for p in self.pedidos if p.numero == numero_pedido), None)
        if pedido is None:
            raise ValueError("Error: no existe ese número de pedido.")
        if pedido.estado != "ACTIVO":
            raise ValueError("Error: ya está anulado.")

        pedido.estado = "ANULADO"
        arr = self.buscar_por_codigo(pedido.codigo_arreglo)
        if arr is not None:
            arr.stock += pedido.cantidad
        return pedido

    def reporte(self):
        activos = [p for p in self.pedidos if p.estado == "ACTIVO"]
        anuladas = [p for p in self.pedidos if p.estado == "ANULADO"]
        total_vendido = sum(p.total for p in activos)
        stock_total = sum(a.stock for a in self.arreglos)
        stock_bajo = [a for a in self.arreglos if a.stock < 5]

        return {
            "total_arreglos": len(self.arreglos),
            "stock_total": stock_total,
            "pedidos_activos": len(activos),
            "pedidos_anulados": len(anuladas),
            "total_vendido": total_vendido,
            "stock_bajo": stock_bajo,
        }
    
    

        

        