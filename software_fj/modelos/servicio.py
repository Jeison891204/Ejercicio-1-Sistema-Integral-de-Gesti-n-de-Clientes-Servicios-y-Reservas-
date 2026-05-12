from abc import ABC, abstractmethod
from modelos.entidad import Entidad


class Servicio(Entidad, ABC):
    """Clase abstracta para servicios."""

    def __init__(self, nombre, costo_base):
        self.nombre = nombre
        self.costo_base = costo_base

    @abstractmethod
    def calcular_costo(self, impuesto=0, descuento=0):
        pass

    @abstractmethod
    def descripcion(self):
        pass