# main.py
# Programa principal de la Biblioteca

from libros import listar_libros, ingresar_libro, buscar_libro, verificar_libro
from clientes import listar_clientes
from prestamos import prestar_libro, devolver_libro, listar_prestamos 

def menu():
    while True:
        print("\n=== SISTEMA DE BIBLIOTECA ===")
        print("1. Listar Libros")
        print("2. Listar Clientes")
        print("3. Prestar Libro")
        print("4. Devolver Libro")
        print("5. Listar Préstamos")
        print("6. Agregar libro")
        print("7. Agregar Cliente")
        print("8. Buscar libro")
        print("9. Salir")

        opcion = input("Seleccione una opción: ")

        if opcion == "1":
            listar_libros()
        
        elif opcion == "2":
            listar_clientes()
        
        elif opcion == "3":
            cliente_id = int(input("Ingrese ID del Cliente: "))
            isbn = input("Ingrese ISBN del Libro: ")
            print(prestar_libro(cliente_id, isbn))

        elif opcion == "4":
            cliente_id = int(input("Ingrese ID del Cliente: "))
            isbn = input("Ingrese ISBN del Libro: ")
            print(devolver_libro(cliente_id, isbn))
        
        elif opcion == "5":
            listar_prestamos()
        
        elif opcion == "6":
            print("Ingresar Libro")
            id_libro = input("Ingrese el ID: ")
            id_isbn = input("Ingrese el ISBN: ")
            id_titulo= input ("Ingrese el titulo: ")
            id_autor = input ("ingrese el autor: ")

            print(ingresar_libro(id_libro, id_isbn, id_titulo, id_autor))
            #listar_libros()

        elif opcion == "7":
            print("Ingresar Cliente")

        #FUNCIONAL BUSCAR LIBRO
        elif opcion == "8":
            print("Ingresar dato de busqueda")
            dato_busqueda = input("Ingrese el dato de consulta: ")
            #Franquisntein
            print(buscar_libro(dato_busqueda))
        
        elif opcion == "9":
            print("!Hasta Pronto")
            break
        
        else:
            print("Opción no válida, intente de nuevo.")

if __name__ == "__main__":
    menu()
