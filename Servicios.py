from modelos.producto import Producto

class Inventario:
    def __init__(self):
        self.productos = []

    def agregar_producto(self, producto):
        # Validar ID único
        if any(p.id == producto.id for p in self.productos):
            return False, "Error: El ID ya existe."
        self.productos.append(producto)
        return True, "Producto agregado con éxito."

    def eliminar_producto(self, id_producto):
        for p in self.productos:
            if p.id == id_producto:
                self.productos.remove(p)
                return True
        return False

    def actualizar_producto(self, id_producto, nueva_cantidad=None, nuevo_precio=None):
        for p in self.productos:
            if p.id == id_producto:
                if nueva_cantidad is not None: p.cantidad = nueva_cantidad
                if nuevo_precio is not None: p.precio = nuevo_precio
                return True
        return False

    def buscar_por_nombre(self, nombre):
        # Coincidencias parciales usando list comprehension
        return [p for p in self.productos if nombre.lower() in p.nombre.lower()]

    def obtener_todos(self):
        return self.productos