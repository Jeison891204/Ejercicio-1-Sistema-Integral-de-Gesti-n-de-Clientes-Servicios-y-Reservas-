from modelos.entidad import Entidad
from excepciones.excepciones import ClienteInvalidoError


class Cliente(Entidad):
    """Clase que representa un cliente."""

    def __init__(self, nombre, correo, telefono):

        if not nombre.strip():
            raise ClienteInvalidoError("El nombre no puede estar vacío")

        if "@" not in correo:
            raise ClienteInvalidoError("Correo inválido")

        if not telefono.isdigit():
            raise ClienteInvalidoError("El teléfono debe contener solo números")

        self.__nombre = nombre
        self.__correo = correo
        self.__telefono = telefono

    def get_nombre(self):
        return self.__nombre

    def get_correo(self):
        return self.__correo

    def get_telefono(self):
        return self.__telefono

    def set_nombre(self, nombre):
        if not nombre.strip():
            raise ClienteInvalidoError("Nombre inválido")
        self.__nombre = nombre

    def mostrar_informacion(self):
        return f"Cliente: {self.__nombre} | Correo: {self.__correo}"