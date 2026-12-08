class Producto:
    """Representa un producto del mundo real en un sistema de inventario."""

    def __init__(self, codigo: str, nombre: str, precio: float, stock: int):
        # Atributos de instancia
        self.codigo = codigo
        self.nombre = nombre
        self.precio = precio
        self.stock = stock

    def mostrar_informacion(self) -> None:
        """Muestra los detalles actuales del producto."""
        print(f"Código: {self.codigo} | Producto: {self.nombre}")
        print(f"Precio unitario: ${self.precio:.2f} | Stock disponible: {self.stock} unidades")
        print("-" * 55)

    def registrar_venta(self, cantidad: int) -> None:
        """Reduce el stock si hay suficientes unidades disponibles."""
        if cantidad <= 0:
            print(f"[{self.nombre}] Error: La cantidad a vender debe ser mayor a cero.\n")
        elif cantidad <= self.stock:
            self.stock -= cantidad
            total = cantidad * self.precio
            print(f"Venta exitosa: {cantidad}x {self.nombre} | Total: ${total:.2f}")
            print(f"Nuevo stock de {self.nombre}: {self.stock} unidades.\n")
        else:
            print(f"Stock insuficiente para {self.nombre}. Disponible: {self.stock} unidades.\n")

    def reabastecer(self, cantidad: int) -> None:
        """Incrementa el inventario del producto."""
        if cantidad > 0:
            self.stock += cantidad
            print(f"Inventario actualizado: +{cantidad} unidades de {self.nombre} (Total: {self.stock}).\n")


# --- Ejecución principal e instanciación de objetos ---
if __name__ == "__main__":
    print("=== SISTEMA DE GESTIÓN DE PRODUCTOS ===\n")

    # Creación de dos objetos diferentes a partir de la clase Producto
    producto_1 = Producto("TEC-001", "Laptop Lenovo V14", 580.00, 10)
    producto_2 = Producto("ACC-045", "Mouse Inalámbrico Ergonómico", 18.50, 25)

    # Uso de métodos en el primer objeto
    producto_1.mostrar_informacion()
    producto_1.registrar_venta(3)
    producto_1.reabastecer(5)

    # Uso de métodos en el segundo objeto
    producto_2.mostrar_informacion()
    producto_2.registrar_venta(30)  # Prueba de validación de stock insuficiente
    producto_2.registrar_venta(4)