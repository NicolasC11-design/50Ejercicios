class Inventario:
    def __init__(self, productos):
        self.productos = productos  

    def mostrar(self):
        for nombre, cantidad in self.productos.items():
            print(f"{nombre}: {cantidad} unidades")

productos = {"Manzanas": 10, "Naranjas": 5, "Peras": 7}
inv = Inventario(productos)
inv.mostrar()