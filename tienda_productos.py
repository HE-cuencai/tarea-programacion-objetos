
# Programa: Gestión básica de productos de una tienda


class Producto:

    # Definición del constructor de la clase Producto
    def __init__(self, nombre, precio, stock):
        self.nombre = nombre
        self.precio = precio
        self.stock = stock

    # Método para mostrar la información del producto
    def mostrar_informacion(self):
        print("Nombre:", self.nombre)
        print("Precio: $", self.precio)
        print("Stock disponible:", self.stock)

    # Método para realizar una venta
    def vender(self, cantidad):
        if cantidad > 0 and cantidad <= self.stock:
            self.stock -= cantidad
            print("Venta realizada correctamente.")
            print("Unidades vendidas:", cantidad)
        else:
            print("No hay suficiente stock o la cantidad no es válida.")


# Creación de dos objetos de la clase Producto
producto1 = Producto("Cuaderno", 2.50, 20)
producto2 = Producto("Mochila", 15.00, 10)


# Utilización de los objetos
print("===== INFORMACIÓN DE LOS PRODUCTOS =====")

print("\nProducto 1:")
producto1.mostrar_informacion()

print("\nProducto 2:")
producto2.mostrar_informacion()


# Simulación de una venta
print("\n===== REGISTRO DE VENTA =====")
producto1.vender(3)


# Mostrar el stock actualizado
print("\n===== STOCK ACTUALIZADO =====")
producto1.mostrar_informacion()
