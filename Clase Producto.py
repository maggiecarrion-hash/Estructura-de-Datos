class Producto:
    def __init__(self, id_p, nombre, cantidad, precio):
        self.__id = id_p  # Atributo privado
        self.__nombre = nombre
        self.__cantidad = cantidad
        self.__precio = precio

    # Getters (para obtener datos)
    @property
    def id(self): return self.__id

    @property
    def nombre(self): return self.__nombre

    @property
    def cantidad(self): return self.__cantidad

    @property
    def precio(self): return self.__precio

    # Setters (para modificar datos)
    @nombre.setter
    def nombre(self, v): self.__nombre = v

    @cantidad.setter
    def cantidad(self, v): self.__cantidad = v

    @precio.setter
    def precio(self, v): self.__precio = v

    def __str__(self):
        return f"ID: {self.__id} | {self.__nombre} | Cant: {self.__cantidad} | ${self.__precio}"

class Inventario:
    def __init__(self):
        self.lista_productos = []

    def agregar(self, p):
        # Validamos que el ID no se repita (Requisito de la tarea)
        if any(prod.id == p.id for prod in self.lista_productos):
            print("Error: Ese ID ya existe.")
            return
        self.lista_productos.append(p)
        print("Producto agregado.")

    def eliminar(self, id_p):
        for p in self.lista_productos:
            if p.id == id_p:
                self.lista_productos.remove(p)
                print("Producto eliminado.")
                return
        print("No se encontró el ID.")

    def actualizar(self, id_p, n_cant=None, n_prec=None):
        for p in self.lista_productos:
            if p.id == id_p:
                if n_cant is not None: p.cantidad = n_cant
                if n_prec is not None: p.precio = n_prec
                print("Producto actualizado.")
                return
        print("No se encontró el ID.")

    def buscar(self, nombre):
        # Coincidencias parciales (Requisito)
        encontrados = [p for p in self.lista_productos if nombre.lower() in p.nombre.lower()]
        return encontrados

    def listar(self):
        if not self.lista_productos:
            print("El inventario está vacío.")
        for p in self.lista_productos:
            print(p)

def ejecutar():
    inv = Inventario()
    while True:
        print("\n--- MENÚ DE INVENTARIO ---")
        print("1. Añadir | 2. Eliminar | 3. Actualizar | 4. Buscar | 5. Listar | 6. Salir")
        op = input("Seleccione opción: ")

        if op == "1":
            try:
                idx = int(input("ID: "))
                nom = input("Nombre: ")
                can = int(input("Cantidad: "))
                pre = float(input("Precio: "))
                inv.agregar(Producto(idx, nom, can, pre))
            except ValueError:
                print("Error: Use números para ID, Cantidad y Precio.")

        elif op == "2":
            try:
                idx = int(input("ID a eliminar: "))
                inv.eliminar(idx)
            except ValueError:
                print("Error: Ingrese un número.")

        elif op == "3":
            try:
                idx = int(input("ID a actualizar: "))
                c_str = input("Nueva cantidad (vacio para omitir): ")
                p_str = input("Nuevo precio (vacio para omitir): ")
                c = int(c_str) if c_str else None
                p = float(p_str) if p_str else None
                inv.actualizar(idx, c, p)
            except ValueError:
                print("Error: Datos inválidos.")

        elif op == "4":
            nom = input("Nombre a buscar: ")
            res = inv.buscar(nom)
            for r in res: print(r)

        elif op == "5":
            inv.listar()

        elif op == "6":
            break

if __name__ == "__main__":
    ejecutar()