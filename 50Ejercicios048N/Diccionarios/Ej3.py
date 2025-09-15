class Precios:
    def __init__(self, articulos):
        self.articulos = articulos

    def calcular_total(self):
        total = 0
        for precio in self.articulos.values():
            total += precio
        print("Total de compra:", total)

articulos = {"Arroz": 2000, "Frijoles": 3500, "Aceite": 8000}
p = Precios(articulos)
p.calcular_total()