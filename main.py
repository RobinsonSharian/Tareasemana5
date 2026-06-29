from modelos.producto import Producto
from modelos.cliente import Cliente
from servicios.restaurante import Restaurante


restaurante = Restaurante("Restaurante El Sabor Costeño")

producto1 = Producto("Arroz con Camaron", 5.50, 20, True)
producto2 = Producto("Pizza Familiar", 12.75, 8, True)
producto3 = Producto("Jugo de Coco", 2.50, 30, False)

cliente1 = Cliente("Luis Hurtado", 25, "0998765121", True)
cliente2 = Cliente("Mario Ruiz", 30, "0987654569", True)
cliente3 = Cliente("Manuel Silva", 41, "0971234897", False)

restaurante.agregar_producto(producto1)
restaurante.agregar_producto(producto2)
restaurante.agregar_producto(producto3)

restaurante.agregar_cliente(cliente1)
restaurante.agregar_cliente(cliente2)
restaurante.agregar_cliente(cliente3)


print("=" * 50)
print(restaurante)
print("=" * 50)

restaurante.mostrar_productos()

restaurante.mostrar_clientes()