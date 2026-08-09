class Instrumento:
    def tocar(self):
        print("Som generico de instrumento")


class Violao(Instrumento):
    def tocar(self):
        print("Violao: Plim plim!")


class Bateria(Instrumento):
    def tocar(self):
        print("Bateria: Bum tss!")


class Piano(Instrumento):
    def tocar(self):
        print("Piano: Plin plon!")


instrumentos = [Violao(), Bateria(), Piano()]

for instrumento in instrumentos:
    instrumento.tocar()
