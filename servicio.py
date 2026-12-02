class Servicio:
    def __init__(self, id: int, nombre: str, descripcion: str, precio: float, duracion_minutos: int, activo: bool = True):
        self.__id = id
        self.__nombre = nombre
        self.__descripcion = descripcion
        self.__precio = precio
        self.__duracion_minutos = duracion_minutos
        self.__activo = activo

    @property
    def id(self) -> int:
        return self.__id

    @property
    def nombre(self) -> str:
        return self.__nombre

    @property
    def descripcion(self) -> str:
        return self.__descripcion

    @property
    def precio(self) -> float:
        return self.__precio

    @property
    def duracion_minutos(self) -> int:
        return self.__duracion_minutos

    @property
    def activo(self) -> bool:
        return self.__activo

    def cambiar_disponibilidad(self, activo: bool) -> None:
        self.__activo = activo

    def actualizar_precio(self, nuevo_precio: float) -> bool:
        if nuevo_precio > 0:
            self.__precio = nuevo_precio
            return True
        return False

    def actualizar_duracion(self, nueva_duracion: int) -> bool:
        if nueva_duracion > 0:
            self.__duracion_minutos = nueva_duracion
            return True
        return False

    def aplicar_descuento(self, porcentaje: float) -> bool:
        if 0 < porcentaje <= 100:
            descuento = self.__precio * (porcentaje / 100)
            self.__precio -= descuento
            return True
        return False

    def obtener_detalle(self) -> str:
        estado = "Disponible" if self.__activo else "No disponible"
        return f"{self.__nombre} ({self.__duracion_minutos} min) - ${self.__precio:,.0f} [{estado}]: {self.__descripcion}"
