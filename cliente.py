class Cliente:
    def __init__(self, id: int, nombre: str, apellido: str, telefono: str, correo: str):
        self.__id = id
        self.__nombre = nombre
        self.__apellido = apellido
        self.__telefono = telefono
        self.__correo = correo

    @property
    def id(self) -> int:
        return self.__id

    @property
    def telefono(self) -> str:
        return self.__telefono

    @property
    def correo(self) -> str:
        return self.__correo

    @property
    def nombre_completo(self) -> str:
        return f"{self.__nombre} {self.__apellido}"

    def obtener_nombre_completo(self) -> str:
        return f"{self.__nombre} {self.__apellido}"

    def actualizar_contacto(self, telefono: str, correo: str) -> bool:
        if telefono.isdigit() and len(telefono) == 10 and "@" in correo:
            self.__telefono = telefono
            self.__correo = correo
            return True
        return False

    def mostrar_info(self) -> str:
        return (
            f"Cliente #{self.__id}: {self.obtener_nombre_completo()} | "
            f"Tel: {self.__telefono} | Correo: {self.__correo}"
        )
