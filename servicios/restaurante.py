# Clase principal del restaurante

class Restaurante:

    def __init__(self, nombre: str):

        self.nombre = nombre
        self.productos = []
        self.clientes = []

    # Agregar productos
    def agregar_producto(self, producto):
        self.productos.append(producto)

    # Agregar clientes
    def agregar_cliente(self, cliente):
        self.clientes.append(cliente)

    # Mostrar productos
    def mostrar_productos(self):

        print("\n====== PRODUCTOS ======\n")

        for producto in self.productos:
            print(producto)
            print("-" * 30)

    # Mostrar clientes
    def mostrar_clientes(self):

        print("\n====== CLIENTES ======\n")

        for cliente in self.clientes:
            print(cliente)
            print("-" * 30)

    def __str__(self):
        return f"Restaurante: {self.nombre}"