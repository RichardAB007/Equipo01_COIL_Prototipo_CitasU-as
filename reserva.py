from datetime import datetime, timedelta
from cliente import Cliente
from manicurista import Manicurista
from servicio import Servicio


class Reserva:
    def __init__(self, id: int, fecha_hora_inicio: datetime, cliente: Cliente, manicurista: Manicurista, servicio: Servicio):
        self.__id = id
        self.__fecha_hora_inicio = fecha_hora_inicio
        self.__cliente = cliente
        self.__manicurista = manicurista
        self.__servicio = servicio
        self.__fecha_hora_fin = self.calcular_hora_fin()
        self.__estado = "Pendiente"

    def calcular_hora_fin(self) -> datetime:
        return self.__fecha_hora_inicio + timedelta(minutes=self.__servicio.duracion_minutos)

    def calcular_total(self) -> float:
        return self.__servicio.precio

    def confirmar(self) -> bool:
        if self.validar_reserva(self.__fecha_hora_inicio) == "Reserva válida":
            self.__estado = "Confirmada"
            return True
        return False

    def cancelar(self) -> None:
        self.__estado = "Cancelada"

    def reprogramar(self, nueva_fecha_hora: datetime) -> bool:
        if self.validar_reserva(nueva_fecha_hora) == "Reserva válida":
            self.__fecha_hora_inicio = nueva_fecha_hora
            self.__fecha_hora_fin = self.calcular_hora_fin()
            self.__estado = "Confirmada"
            return True
        return False

    def mostrar_resumen(self) -> str:
        return (
            f"Reserva #{self.__id} [{self.__estado}]\n"
            f"  Cliente: {self.__cliente.obtener_nombre_completo()}\n"
            f"  Manicurista: {self.__manicurista.nombre_completo}\n"
            f"  Servicio: {self.__servicio.nombre}\n"
            f"  Horario: {self.__fecha_hora_inicio.strftime('%Y-%m-%d %H:%M')} a {self.__fecha_hora_fin.strftime('%H:%M')}\n"
            f"  Total a pagar: ${self.calcular_total():,.0f}"
        )

    def validar_reserva(self, fecha_hora: datetime) -> str:

        if not self.__manicurista.puede_realizar(self.__servicio):
            return "La manicurista no tiene la especialidad requerida."

        if not self.__manicurista.esta_disponible(
                fecha_hora, self.__servicio.duracion_minutos):
            return "Manicurista no disponible o cita fuera del horario laboral."

        return "Reserva válida"

    def obtener_estado(self) -> str:
        return self.__estado