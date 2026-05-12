from excepciones.excepciones import ReservaError


class Reserva:
    """Clase encargada de gestionar reservas."""

    def __init__(self, cliente, servicio, duracion):

        if duracion <= 0:
            raise ReservaError("La duración debe ser mayor a cero")

        self.cliente = cliente
        self.servicio = servicio
        self.duracion = duracion
        self.estado = "Pendiente"

    def confirmar_reserva(self):
        self.estado = "Confirmada"

    def cancelar_reserva(self):
        self.estado = "Cancelada"

    def procesar_reserva(self):

        try:
            costo = self.servicio.calcular_costo(impuesto=10)
            self.confirmar_reserva()

            return (
                f"Reserva procesada correctamente\n"
                f"Cliente: {self.cliente.get_nombre()}\n"
                f"Servicio: {self.servicio.nombre}\n"
                f"Costo total: {costo}\n"
                f"Estado: {self.estado}"
            )

        except Exception as e:
            raise ReservaError("Error al procesar la reserva") from e