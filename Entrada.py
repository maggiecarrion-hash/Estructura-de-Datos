from modelos.producto import "Modelos"
from servicios.inventario import "Servicio"

def menu() -> None:
    mi_inventario = Inventario

    while True:
        print("\n--- GESTIÓN DE TIENDA ---")
        print("1. Añadir producto")
        print("2. Eliminar producto")
        print("3. Actualizar producto")
        print("4. Buscar producto")
        print("5. Listar inventario")
        print("6. Salir")

        opcion = input("Seleccione una opción: ")

        if opcion == "1":
            try:
                id_p = int(input("ID: "))
                nombre = input("Nombre: ")
                cant = int(input("Cantidad: "))
                precio = float(input("Precio: "))
                nuevo_p = Producto(id_p, nombre, cant, precio)
                mi_inventario.añadir_producto(nuevo_p)
            except ValueError:
                print("Error: Ingrese valores numéricos válidos para ID, cantidad y precio.")

        elif opcion == "2":
            id_p = int(input("ID del producto a eliminar: "))
            mi_inventario.eliminar_producto(id_p)

        elif opcion == "3":
            id_p = int(input("ID del producto a actualizar: "))
            print("Deje en blanco si no desea cambiar el valor.")
            cant_str = input("Nueva cantidad: ")
            prec_str = input("Nuevo precio: ")

            cant = int(cant_str) if cant_str else None
            prec = float(prec_str) if prec_str else None
            mi_inventario.actualizar_producto(id_p, cant, prec)

        elif opcion == "4":
            nombre = input("Nombre a buscar: ")
            resultados = mi_inventario.buscar_por_nombre(nombre)
            if resultados:
                for r in resultados: print(r)
            else:
                print("🔍 No se encontraron coincidencias.")

        elif opcion == "5":
            mi_inventario.mostrar_inventario()

        elif opcion == "6":
            print("Saliendo del sistema... ¡Adiós!")
            break
        else:
            print('Opción no válida.')

if __name__ == "__main__":
    menu()