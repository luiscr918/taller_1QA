# FACADE

class InyeccionCombustible:
    """Clase que gestiona el suministro de combustible al motor."""
    def preparar(self):
        print("Inyectando combustible...")


class Arrancador:
    """Clase encargada de activar el mecanismo físico de giro del motor."""
    def girar(self):
        print(" El motor de arranque está girando...")


class LucesTablero:
    """Clase que verifica los sensores y alertas del vehículo."""
    def verificar(self):
        print(" Escaneando sensores del tablero...")


class CarFacade:
    """Simplifica la interacción con múltiples sistemas complejos
    para que el usuario solo tenga que llamar a un método."""
    
    def __init__(self):
        self.gas = InyeccionCombustible()
        self.start = Arrancador()
        self.luces = LucesTablero()

    def encender_auto(self):
        self.luces.verificar()
        self.gas.preparar()
        self.start.girar()
        print("--- EL AUTO ESTÁ LISTO PARA CONDUCIR ---")


mi_auto = CarFacade()
mi_auto.encender_auto()