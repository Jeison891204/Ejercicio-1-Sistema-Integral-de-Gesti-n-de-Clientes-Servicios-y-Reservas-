from modelos.servicio import Servicio


class ReservaSala(Servicio):

    def __init__(self, nombre, costo_base, capacidad):
        super().__init__(nombre, costo_base)
        self.capacidad = capacidad

    def calcular_costo(self, impuesto=0, descuento=0):
        total = self.costo_base + impuesto - descuento
        return total

    def descripcion(self):
        return f"Reserva de sala para {self.capacidad} personas"

    def mostrar_informacion(self):
        return self.descripcion()