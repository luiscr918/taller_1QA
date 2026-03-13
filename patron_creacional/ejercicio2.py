# singleton
class AppConfig:
    """Clase que centraliza la configuración de la aplicación, garantizando
    que exista una única instancia en todo el programa."""

    _instancia = None

    def __new__(cls):
        """Método especial para controlar la creación del objeto.
        Si la instancia no existe, la crea; si ya existe, devuelve la misma."""
        if cls._instancia is None:
            cls._instancia = super(AppConfig, cls).__new__(cls)
            cls._instancia.idioma = "Español"
            cls._instancia.tema = "Oscuro"
        return cls._instancia


config1 = AppConfig()
config2 = AppConfig()
print(config1 is config2)
