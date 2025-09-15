class Ciudades:
    def __init__(self, poblaciones):
        self.poblaciones = poblaciones

    def mostrar(self):
        for ciudad, poblacion in self.poblaciones.items():
            print(f"{ciudad}: {poblacion} habitantes")

poblaciones = {"Bogotá": 8000000, "Medellín": 2500000, "Cali": 2200000}
c = Ciudades(poblaciones)
c.mostrar()