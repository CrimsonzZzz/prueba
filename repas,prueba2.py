estudiantes = []
def agregar_estudiantes():
    """Registra un nuevo estudiante validando que los datos sean correctos."""
    try:
        id =int(input("digite su id: "))
    except ValueError:
        print("Error:  el ID debe ser un número")
        return
    # Validación para evitar IDs duplicados
    for estudiante in estudiantes:
        if estudiante["id"] == id:
            print("ID ya existe")
            return

    nombre = input("digite su nombre: ")
    try:
        edad = int(input("digite su edad: "))
    except:
        print("Error: la edad debe ser un numero")
        return
    carrera = input("digite su carrera: ")
    estado = input("digite su estado: ")

# Creación del diccionario del estudiante
    estudiante = {
            "id": id,
            "nombre": nombre,
            "edad": edad,
            "carrera": carrera,
            "estado": estado
    }
    estudiantes.append(estudiante)
    print("estudiante agregado: ")
    print(estudiantes)


def buscar_estudiante():
    """Busca un estudiante por su ID único."""
    id_buscar = int(input("ingrese el id: "))
    for estudiante in estudiantes:
        if estudiante ["id"] == id_buscar:
            print("estudiante encontrado: ")
            print(estudiante)
            return
    print("no se encontro el estudiante")

def listar_estudiantes():
    """Muestra todos los estudiantes registrados actualmente."""
    for estudiante in estudiantes:
        print(estudiante)


def actualizar_estudiante():
    """Busca un estudiante y permite modificar sus datos."""
    id_buscar = int(input("ID del estudiante a actualizar: "))

    for estudiante in estudiantes:
        if estudiante["id"] == id_buscar:
            estudiante["nombre"] = input("Nuevo nombre: ")
            estudiante["edad"] = int(input("Nueva edad: "))
            estudiante["carrera"] = input("Nueva carrera: ")
            estudiante["estado"] = input("Nuevo estado: ")

            print("Estudiante actualizado")
            return

    print("No se encontró el estudiante")


def eliminar_estudiante():
    """Elimina un registro de la lista mediante el ID."""
    id_buscar = int(input("ID del estudiante a eliminar: "))

    for estudiante in estudiantes:
        if estudiante["id"] == id_buscar:
            estudiantes.remove(estudiante)
            print("Estudiante eliminado")
            return

    print("No se encontró el estudiante")


# --- MENÚ PRINCIPAL ---
while True:
    print("\n1. Agregar estudiante")
    print("2. Buscar estudiante")
    print("3. Listar estudiantes")
    print("4. actualizar estudiante")
    print("5. eliminar estudiante")
    print("6. salir")

    opcion = input("Seleccione una opción: ")

    if opcion == "1":
        agregar_estudiantes()
    elif opcion == "2":
        buscar_estudiante()
    elif opcion == "3":
        listar_estudiantes()
    elif opcion == "4":
        actualizar_estudiante()
    elif opcion == "5":
        eliminar_estudiante()
    elif opcion =="6":
        break
    else:
        print("Opción inválida")
