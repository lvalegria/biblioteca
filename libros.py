# libros.py
# Módulo de gestión de libros

libros = [
    {"ID":"1","ISBN": "978-958-01-0001-1", "titulo": "Cien Años de Soledad", "autor": "Gabriel García Márquez", "disponible": True},
    {"ID":"2","ISBN": "978-958-01-0002-2", "titulo": "El Amor en los Tiempos del Cólera", "autor": "Gabriel García Márquez", "disponible": True},
    {"ID":"3","ISBN": "978-958-01-0003-3", "titulo": "La Vorágine", "autor": "José Eustasio Rivera", "disponible": True},
    {"ID":"4","ISBN": "978-958-01-0004-4", "titulo": "María", "autor": "Jorge Isaacs", "disponible": True},
    {"ID":"5","ISBN": "978-958-01-0005-5", "titulo": "El Principito", "autor": "Antoine de Saint-Exupéry", "disponible": True},
    {"ID":"6","ISBN": "978-958-01-0006-6", "titulo": "Don Quijote de la Mancha", "autor": "Miguel de Cervantes", "disponible": True},
    {"ID":"7","ISBN": "978-958-01-0007-7", "titulo": "Crónica de una Muerte Anunciada", "autor": "Gabriel García Márquez", "disponible": True},
    {"ID":"8","ISBN": "978-958-01-0008-8", "titulo": "Pedro Páramo", "autor": "Juan Rulfo", "disponible": True},
    {"ID":"9","ISBN": "978-958-01-0009-9", "titulo": "Rayuela", "autor": "Julio Cortázar", "disponible": True},
    {"ID":"10","ISBN": "978-958-01-0010-0", "titulo": "La Ciudad y los Perros", "autor": "Mario Vargas Llosa", "disponible": True},
    {"ID":"11","ISBN": "978-958-01-0011-1", "titulo": "Conversación en La Catedral", "autor": "Mario Vargas Llosa", "disponible": True},
    {"ID":"12","ISBN": "978-958-01-0012-2", "titulo": "La Casa Verde", "autor": "Mario Vargas Llosa", "disponible": True},
    {"ID":"13","ISBN": "978-958-01-0013-3", "titulo": "Pantaleón y las Visitadoras", "autor": "Mario Vargas Llosa", "disponible": True},
    {"ID":"14","ISBN": "978-958-01-0014-4", "titulo": "El Otoño del Patriarca", "autor": "Gabriel García Márquez", "disponible": True},
    {"ID":"15","ISBN": "978-958-01-0015-5", "titulo": "Memoria de mis Putas Tristes", "autor": "Gabriel García Márquez", "disponible": True},
    {"ID":"16","ISBN": "978-958-01-0016-6", "titulo": "Del Amor y Otros Demonios", "autor": "Gabriel García Márquez", "disponible": True},
    {"ID":"17","ISBN": "978-958-01-0017-7", "titulo": "Ensayo sobre la Ceguera", "autor": "José Saramago", "disponible": True},
    {"ID":"18","ISBN": "978-958-01-0018-8", "titulo": "La Peste", "autor": "Albert Camus", "disponible": True},
    {"ID":"19","ISBN": "978-958-01-0019-9", "titulo": "El Extranjero", "autor": "Albert Camus", "disponible": True},
    {"ID":"20","ISBN": "978-958-01-0020-0", "titulo": "1984", "autor": "George Orwell", "disponible": True},
    {"ID":"21","ISBN": "978-958-01-0021-1", "titulo": "Rebelión en la Granja", "autor": "George Orwell", "disponible": True},
    {"ID":"22","ISBN": "978-958-01-0022-2", "titulo": "Fahrenheit 451", "autor": "Ray Bradbury", "disponible": True},
    {"ID":"23","ISBN": "978-958-01-0023-3", "titulo": "Crimen y Castigo", "autor": "Fiódor Dostoyevski", "disponible": True},
    {"ID":"24","ISBN": "978-958-01-0024-4", "titulo": "Los Hermanos Karamazov", "autor": "Fiódor Dostoyevski", "disponible": True},
    {"ID":"25","ISBN": "978-958-01-0025-5", "titulo": "Guerra y Paz", "autor": "León Tolstói", "disponible": True},
    {"ID":"26","ISBN": "978-958-01-0026-6", "titulo": "Anna Karénina", "autor": "León Tolstói", "disponible": True},
    {"ID":"27","ISBN": "978-958-01-0027-7", "titulo": "Madame Bovary", "autor": "Gustave Flaubert", "disponible": True},
    {"ID":"28","ISBN": "978-958-01-0028-8", "titulo": "La Divina Comedia", "autor": "Dante Alighieri", "disponible": True},
    {"ID":"29","ISBN": "978-958-01-0029-9", "titulo": "La Odisea", "autor": "Homero", "disponible": True},
    {"ID":"30","ISBN": "978-958-01-0030-0", "titulo": "La Ilíada", "autor": "Homero", "disponible": True},
    {"ID":"31","ISBN": "978-958-01-0031-1", "titulo": "Orgullo y Prejuicio", "autor": "Jane Austen", "disponible": True},
    {"ID":"32","ISBN": "978-958-01-0032-2", "titulo": "Emma", "autor": "Jane Austen", "disponible": True},
    {"ID":"33","ISBN": "978-958-01-0033-3", "titulo": "Moby Dick", "autor": "Herman Melville", "disponible": True},
    {"ID":"34","ISBN": "978-958-01-0034-4", "titulo": "Hamlet", "autor": "William Shakespeare", "disponible": True},
    {"ID":"35","ISBN": "978-958-01-0035-5", "titulo": "Macbeth", "autor": "William Shakespeare", "disponible": True},
    {"ID":"36","ISBN": "978-958-01-0036-6", "titulo": "Otelo", "autor": "William Shakespeare", "disponible": True},
    {"ID":"37","ISBN": "978-958-01-0037-7", "titulo": "Romeo y Julieta", "autor": "William Shakespeare", "disponible": True},
    {"ID":"38","ISBN": "978-958-01-0038-8", "titulo": "El Retrato de Dorian Gray", "autor": "Oscar Wilde", "disponible": True},
    {"ID":"39","ISBN": "978-958-01-0039-9", "titulo": "Drácula", "autor": "Bram Stoker", "disponible": True},
    {"ID":"40","ISBN": "978-958-01-0040-0", "titulo": "Frankenstein", "autor": "Mary Shelley", "disponible": True}
]

def listar_libros():
    for libro in libros:
        estado = "Disponible" if libro["disponible"] else "Prestado"
        print(f"{libro['ID']} - {libro['ISBN']} - {libro['titulo']} ({libro['autor']}) - {estado}")

def verificar_libro(ID):
    #Franquinstein 
    for libro in libros:
        if libro["ID"] == ID:
            return libro
    return None

def buscar_libro(dato_busqueda):
    #DECLARAMOS UN ALISTA NUEVA
    librosVarios=[]
    for libro in libros:
        
        if libro["ID"] == dato_busqueda or libro["ISBN"] == dato_busqueda or libro["titulo"] == dato_busqueda or libro["autor"] == dato_busqueda: 
            #CREAMOS UNA LISTA DE COMPRESION
            linea = " ".join([f"{llave}:{valor}" for llave, valor in libro.items()])
            #GUARDAMOS LOS REGISTROS EN LA LISTA NUEVA
            librosVarios.append(linea)

    return librosVarios

def ingresar_libro(id_libro, id_isbn, id_titulo, id_autor):
    buscarLibro = verificar_libro(id_libro)
    if buscarLibro["ID"] == id_libro:
        return f"El libro ya existe '{buscarLibro}'"        
    else:
        nuevo_Libro = {
            "ID": id_libro,
            "ISBN": id_isbn,
            "titulo": id_titulo,
            "autor": id_autor,
            "disponible": True,
        }
        libros.append(nuevo_Libro)
        return f"Libro '{id_titulo}' ingresado con éxito. "

        

    