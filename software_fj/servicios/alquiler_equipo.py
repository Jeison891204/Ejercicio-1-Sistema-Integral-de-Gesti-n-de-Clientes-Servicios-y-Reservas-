from modelos.servicio import Servicio


class AlquilerEquipo(Servicio):

    def __init__(self, nombre, costo_base, tipo_equipo):
        super().__init__(nombre, costo_base)
        self.tipo_equipo = tipo_equipo

    def calcular_costo(self, impuesto=0, descuento=0):
        total = self.costo_base * 1.10
        total = total + impuesto - descuento
        return total

    def descripcion(self):
        return f"Alquiler de equipo tipo {self.tipo_equipo}"

    def mostrar_informacion(self):
        return self.descripcion()