class Equipo:
    def __init__(self, nombre = "", partidosG = 0, partidosP = 0, setGanados = 0 ):
        self.nombre = nombre
        self.partidosG = partidosG
        self.partidosP = partidosP
        self.setGanados = setGanados
    
    def registrarSet(self):
        self.setGanados += 1

    def resetearSet(self):
        self.setGanados = 0
    
    def ganarPartido(self):
        self.partidosG += 1
        self.resetearSet
    
    def perderPartido(self):
        self.partidosP += 1
        self.resetearSet

    def puntos():
        return random.randint(10, 28)