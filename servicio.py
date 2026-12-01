class Servicio:
    def __init__(self, id: int, nombre: str, descripcion: str, precio: float, duracion_minutos: int):
        self.__id = id
        self.__nombre = nombre
        self.__descripcion = descripcion
        self.__precio = precio
        self.__duracion_minutos = duracion_minutos

    @property
    def nombre(self) -> str:
        return self.__nombre

    @property
    def precio(self) -> float:
        return self.__precio

    @property
    def duracion_minutos(self) -> int:
        return self.__duracion_minutos

    def actualizar_precio(self, nuevo_precio: float) -> None:
        if nuevo_precio > 0:
            self.__precio = nuevo_precio

    def obtener_detalle(self) -> str:
        return f"{self.__nombre} ({self.__duracion_minutos} min) - ${self.__precio:,.0f}: {self.__descripcion}"