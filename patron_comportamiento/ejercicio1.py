# OBSERVER
class AgenciaNoticias:
    """Clase Sujeto (Observable): Mantiene una lista de suscriptores y les
    notifica automáticamente cualquier cambio o publicación nueva."""

    def __init__(self):
        self.suscriptores = []

    def suscribir(self, usuario):
        print(f" Nuevo suscriptor registrado: {usuario.nombre}")
        self.suscriptores.append(usuario)

    def publicar(self, noticia):
        print(f" Notificando a {len(self.suscriptores)} suscriptores...")
        for s in self.suscriptores:
            s.recibir_noticia(noticia)


class Suscriptor:
    """Clase Observador: Reacciona cuando recibe una notificación
    del sujeto al que está suscrito."""

    def __init__(self, nombre):
        self.nombre = nombre

    def recibir_noticia(self, noticia):
        print(f" {self.nombre} ha leído: {noticia}")


cnn = AgenciaNoticias()


juan = Suscriptor("Juan")
maria = Suscriptor("Maria")


cnn.suscribir(juan)
cnn.suscribir(maria)


cnn.publicar("¡Python es el lenguaje del año!")
