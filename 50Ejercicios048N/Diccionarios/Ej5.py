class Agenda:
    def __init__(self, contactos):
        self.contactos = contactos

    def mostrar_contactos(self):
        for nombre, telefono in self.contactos.items():
            print(f"{nombre} -> {telefono}")

contactos = {"Ana": "12345", "Luis": "67890", "Marta": "54321"}
a = Agenda(contactos)
a.mostrar_contactos()