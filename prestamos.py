# prestamos.py
# Módulo de gestión de préstamos

##importar librerias y funciones
from libros import verificar_libro
from clientes import buscar_cliente
from libros import listar_libros

prestamos = []

#def corresponde a llamar una funcion
def prestar_libro(cliente_id, libro_id):
    cliente = buscar_cliente(cliente_id)
    libro = verificar_libro(libro_id)

    if not cliente:
        return  "Cliente no encontrado."
    if not libro:
        return "Libro no encontrado."
    if not libro["disponible"]:
        return cliente_id

    libro["disponible"] = False
    prestamos.append({"cliente_id": cliente_id, "libro_id": libro_id})
    return f"Libro '{libro['titulo']}' prestado a {cliente['nombre']}."

def devolver_libro(cliente_id, libro_id):
    for prestamo in prestamos:
        if prestamo["cliente_id"] == cliente_id and prestamo["libro_id"] == libro_id:
            prestamos.remove(prestamo)
            libro = verificar_libro(libro_id)
            libro["disponible"] = True
            return f"Libro '{libro['titulo']}' devuelto con éxito."
    return "Préstamo no encontrado."

def listar_prestamos():
    if not prestamos:
        print("No hay préstamos registrados.")
        return

    for prestamo in prestamos:
        cliente = buscar_cliente(prestamo["cliente_id"])
        libro = verificar_libro(prestamo["libro_id"])
        print(f"{cliente['nombre']} tiene prestado '{libro['titulo']}'")




    