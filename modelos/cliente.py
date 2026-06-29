# Clase que representa un cliente

class Cliente:

    def __init__(self, nombre: str, edad: int, telefono: str, activo: bool):
        self.nombre = nombre
        self.edad = edad
        self.telefono = telefono
        self.activo = activo

    def __str__(self):

        estado = "Activo" if self.activo else "Inactivo"

        return (
            f"Cliente: {self.nombre}\n"
            f"Edad: {self.edad}\n"
            f"Teléfono: {self.telefono}\n"
            f"Estado: {estado}"
        )