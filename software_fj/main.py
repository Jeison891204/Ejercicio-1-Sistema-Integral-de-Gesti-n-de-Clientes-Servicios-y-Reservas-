import logging

from modelos.cliente import Cliente
from modelos.reserva import Reserva

from servicios.reserva_sala import ReservaSala
from servicios.alquiler_equipo import AlquilerEquipo
from servicios.asesoria import AsesoriaEspecializada

from excepciones.excepciones import (
    ClienteInvalidoError,
    ReservaError,
    ServicioNoDisponibleError
)


logging.basicConfig(
    filename="logs.txt",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)


clientes = []
reservas = []


print("=" * 60)
print("SISTEMA INTEGRAL SOFTWARE FJ")
print("=" * 60)


# OPERACIÓN 1
try:
    cliente1 = Cliente("Carlos Perez", "carlos@gmail.com", "300123456")
    clientes.append(cliente1)
    logging.info("Cliente registrado correctamente")

except ClienteInvalidoError as e:
    logging.error(e)


# OPERACIÓN 2
try:
    cliente2 = Cliente("", "correo.com", "abc")
    clientes.append(cliente2)

except ClienteInvalidoError as e:
    logging.error(f"Error de cliente: {e}")
    print(f"ERROR: {e}")


# OPERACIÓN 3
try:
    sala = ReservaSala("Sala VIP", 200, 20)
    print(sala.descripcion())
    logging.info("Servicio Sala creado")

except Exception as e:
    logging.error(e)


# OPERACIÓN 4
try:
    equipo = AlquilerEquipo("Computadores", 300, "Laptop")
    print(equipo.descripcion())
    logging.info("Servicio Equipo creado")
    print("\nSistema ejecutado correctamente")
except Exception as e:
    logging.error(e)    

# OPERACIÓN 5
    logging.error(e)


# OPERACIÓN 7
try:
    reserva2 = Reserva(cliente1, equipo, -5)
    reservas.append(reserva2)

except ReservaError as e:
    logging.error(f"Error en reserva: {e}")
    print(f"ERROR: {e}")


# OPERACIÓN 8
try:
    reserva3 = Reserva(cliente1,AsesoriaEspecializada,3)
    reservas.append(reserva3)

    print(reserva3.procesar_reserva())

    logging.info("Reserva asesoría completada")

except ReservaError as e:
    logging.error(e)


# OPERACIÓN 9
try:

    servicio_nulo = None

    if servicio_nulo is None:
        raise ServicioNoDisponibleError("Servicio no disponible")

except ServicioNoDisponibleError as e:
    logging.error(e)
    print(f"ERROR: {e}")


# OPERACIÓN 10
try:
    cliente3 = Cliente("Maria Lopez", "maria@gmail.com", "301987654")
    clientes.append(cliente3)

    reserva4 = Reserva(cliente3, sala, 1)

    print(reserva4.procesar_reserva())

    logging.info("Última operación ejecutada correctamente")

except Exception as e:
    logging.error(e)

finally:
    print("\nSistema ejecutado correctamente")    