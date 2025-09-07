# clientes.py
# Módulo de gestión de clientes

clientes = [
    {"id": 1, "nombre": "Ana Torres", "telefono": "3001112233"},
    {"id": 2, "nombre": "Luis Gómez", "telefono": "3002223344"},
    {"id": 3, "nombre": "María López", "telefono": "3003334455"},
    {"id": 4, "nombre": "Carlos Pérez", "telefono": "3004445566"},
    {"id": 5, "nombre": "Jorge Ramírez", "telefono": "3005556677"},
    {"id": 6, "nombre": "Lucía Fernández", "telefono": "3006667788"},
    {"id": 7, "nombre": "Pedro Castro", "telefono": "3007778899"},
    {"id": 8, "nombre": "Marta Rodríguez", "telefono": "3008889900"},
    {"id": 9, "nombre": "Sofía Morales", "telefono": "3011112233"},
    {"id": 10, "nombre": "Andrés García", "telefono": "3012223344"},
    {"id": 11, "nombre": "Camila Ramírez", "telefono": "3013334455"},
    {"id": 12, "nombre": "Felipe Vargas", "telefono": "3014445566"},
    {"id": 13, "nombre": "Valentina Herrera", "telefono": "3015556677"},
    {"id": 14, "nombre": "Juan Ruiz", "telefono": "3016667788"},
    {"id": 15, "nombre": "Gabriela Silva", "telefono": "3017778899"},
    {"id": 16, "nombre": "Daniel Martínez", "telefono": "3018889900"},
    {"id": 17, "nombre": "Isabela Díaz", "telefono": "3021112233"},
    {"id": 18, "nombre": "Mateo Gutiérrez", "telefono": "3022223344"},
    {"id": 19, "nombre": "Laura Peña", "telefono": "3023334455"},
    {"id": 20, "nombre": "Ricardo Suárez", "telefono": "3024445566"},
    {"id": 21, "nombre": "Natalia Vargas", "telefono": "3025556677"},
    {"id": 22, "nombre": "Sebastián Torres", "telefono": "3026667788"},
    {"id": 23, "nombre": "Paula Romero", "telefono": "3027778899"},
    {"id": 24, "nombre": "Esteban Medina", "telefono": "3028889900"},
    {"id": 25, "nombre": "Carolina Ortiz", "telefono": "3031112233"},
    {"id": 26, "nombre": "David Mendoza", "telefono": "3032223344"},
    {"id": 27, "nombre": "Juliana Rojas", "telefono": "3033334455"},
    {"id": 28, "nombre": "Andrés Torres", "telefono": "3034445566"},
    {"id": 29, "nombre": "Catalina Espinosa", "telefono": "3035556677"},
    {"id": 30, "nombre": "Manuel Herrera", "telefono": "3036667788"},
    {"id": 31, "nombre": "Lorena Ramírez", "telefono": "3037778899"},
    {"id": 32, "nombre": "Camilo Jiménez", "telefono": "3038889900"},
    {"id": 33, "nombre": "Patricia Vargas", "telefono": "3041112233"},
    {"id": 34, "nombre": "Mauricio Cárdenas", "telefono": "3042223344"},
    {"id": 35, "nombre": "Liliana Torres", "telefono": "3043334455"},
    {"id": 36, "nombre": "Héctor Morales", "telefono": "3044445566"},
    {"id": 37, "nombre": "Verónica Ruiz", "telefono": "3045556677"},
    {"id": 38, "nombre": "Cristian Pardo", "telefono": "3046667788"},
    {"id": 39, "nombre": "Daniela Serrano", "telefono": "3047778899"},
    {"id": 40, "nombre": "Álvaro Gómez", "telefono": "3048889900"}
]

def listar_clientes():
    for cliente in clientes:
        print(f"ID: {cliente['id']} - {cliente['nombre']} - Tel: {cliente['telefono']}")

def buscar_cliente(cliente_id):
    for cliente in clientes:
        if cliente["id"] == cliente_id:
            return cliente
    return None
