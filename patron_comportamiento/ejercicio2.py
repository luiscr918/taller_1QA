# Command
class Calculadora:
    """Clase Receptor: Contiene la lógica real de las operaciones
    matemáticas"""

    def __init__(self):
        self.valor = 0

    def sumar(self, n):
        self.valor += n
        print(f" Sumando {n}. Nuevo valor: {self.valor}")

    def restar(self, n):
        self.valor -= n
        print(f" Restando {n}. Nuevo valor: {self.valor}")


class ComandoSuma:
    """Clase Comando Concreto: Encapsula la petición de suma como un objeto,
    vinculando al receptor (calculadora) con una acción específica."""
    def __init__(self, calc, monto):
        self.calc = calc
        self.monto = monto

    def ejecutar(self):
        print(f"Ejecutando orden de suma por {self.monto} unidades...")
        self.calc.sumar(self.monto)
class ComandoResta:
    """Clase Comando Concreto: Encapsula la petición de resta como un objeto,
    vinculando al receptor (calculadora) con una acción específica."""
    def __init__(self, calc, monto):
        self.calc = calc
        self.monto = monto

    def ejecutar(self):
        print(f"Ejecutando orden de resta por {self.monto} unidades...")
        self.calc.restar(self.monto)




mi_calc = Calculadora()
cmd = ComandoSuma(mi_calc, 10)
cmd.ejecutar()
print(f"Resultado: {mi_calc.valor}")
cmd = ComandoResta(mi_calc, 2)
cmd.ejecutar()
print(f"Resultado: {mi_calc.valor}")
