# FACTORY METHOD
from abc import ABC, abstractmethod


class Personaje(ABC):
    """Clase abstracta que define la interfaz para los distintos tipos de guerreros."""

    @abstractmethod
    def atacar(self):
        pass


class Guerrero(Personaje):
    """Producto concreto: Un personaje que ataca cuerpo a cuerpo."""

    def atacar(self):
        return "Atacando con espada: ¡Daño físico cercano!"


class Mago(Personaje):
    """Producto concreto: Un personaje que usa habilidades mágicas."""

    def atacar(self):
        return "Lanzando hechizo de fuego: ¡Daño mágico a distancia!"


class GeneradorPersonajes:
    """Clase creadora: Es la 'fábrica' que decide qué tipo de personaje
    instanciar dependiendo de la clase elegida por el jugador."""

    def crear_personaje(self, clase):
        if clase == "guerrero":
            return Guerrero()
        elif clase == "mago":
            return Mago()
        raise ValueError("La clase de personaje no existe.")


fabrica = GeneradorPersonajes()
p1 = fabrica.crear_personaje("guerrero")
print(f"Jugador 1: {p1.atacar()}")
p2 = fabrica.crear_personaje("mago")
print(f"Jugador 2: {p2.atacar()}")
