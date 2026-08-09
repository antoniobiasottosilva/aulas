class Instrumento:
    def tocar(self):
        print("Som generico de instrumento")


class Violao(Instrumento):
    def tocar(self):
        print("Violao: Plim ")


class Bateria(Instrumento):
    def tocar(self):
        print("Bateria: bada bum")


class Piano(Instrumento):
    def tocar(self):
        print("Piano: pi pi pi")


instrumentos = [Violao(), Bateria(), Piano()]

for instrumento in instrumentos:
    instrumento.tocar()
