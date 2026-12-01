from datetime import datetime, time, timedelta
from servicio import Servicio


class Manicurista:
    def __init__(self, id: int, nombre: str, apellido: str, especialidad: str, hora_inicio_turno: time, hora_fin_turno: time, activo: bool = True):
        self.__id = id
        self.__nombre = nombre
        self.__apellido = apellido
        self.__especialidad = especialidad
        self.__hora_inicio_turno = hora_inicio_turno
        self.__hora_fin_turno = hora_fin_turno
        self.__activo = activo

    @property
    def nombre_completo(self) -> str:
        return f"{self.__nombre} {self.__apellido}"

    def cambiar_disponibilidad(self, activo: bool) -> None:
        self.__activo = activo

    def puede_realizar(self, servicio: Servicio) -> bool:
        return self.__especialidad.lower() in servicio.nombre.lower()

    def esta_disponible(self, fecha_hora: datetime, duracion_minutos: int) -> bool:
        if not self.__activo:
            return False
        hora_inicio = fecha_hora.time()
        hora_fin = (fecha_hora + timedelta(minutes=duracion_minutos)).time()
        return hora_inicio >= self.__hora_inicio_turno and hora_fin <= self.__hora_fin_turno

    def obtener_horario(self) -> str:
        return (
            f"Manicurista: {self.nombre_completo}\n"
            f"Especialidad: {self.__especialidad}\n"
            f"Horario: {self.__hora_inicio_turno.strftime('%H:%M')} "
            f"a {self.__hora_fin_turno.strftime('%H:%M')}"
        )