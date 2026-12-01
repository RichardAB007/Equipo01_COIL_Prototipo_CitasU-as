class Cliente:
    def __init__(self, id: int, nombre: str, apellido: str, telefono: str, correo: str):
        self.__id = id
        self.__nombre = nombre
        self.__apellido = apellido
        self.__telefono = telefono
        self.__correo = correo

    def actualizar_contacto(self, telefono: str, correo: str) -> None:
        self.__telefono = telefono
        self.__correo = correo

    def obtener_nombre_completo(self) -> str:
        return f"{self.__nombre} {self.__apellido}"