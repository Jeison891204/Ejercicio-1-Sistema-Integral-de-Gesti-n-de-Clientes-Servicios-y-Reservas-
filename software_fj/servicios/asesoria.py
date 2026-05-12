from modelos.servicio import Servicio


class AsesoriaEspecializada(Servicio):

    def __init__(self, nombre, costo_base, especialista):
        super().__init__(nombre, costo_base)
        self.especialista = especialista

    def calcular_costo(self, impuesto=0, descuento=0):
        total = self.costo_base * 1.20
        total = total + impuesto - descuento
        return total

    def descripcion(self):
        return f"Asesoría especializada con {self.especialista}"

    def mostrar_informacion(self):
        return self.descripcion()