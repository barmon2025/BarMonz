import json

def crear_registro(nombre, telefono, email, poblacion, grupoParroquial, unidadPastoral, moderador, telModerador, arciprestazgo, telArcipreste, animador, telAnimador):
    registro = {
        "nombre": nombre,
        "telefono": telefono,
        "email": email,
        "poblacion": poblacion,
        "grupoParroquial": grupoParroquial,
        "unidadPastoral": unidadPastoral,
        "moderador": moderador,
        "telModerador": telModerador,
        "arciprestazgo": arciprestazgo,
        "telArcipreste": telArcipreste,
        "animador": animador,
        "telAnimador": telAnimador
    }
    return registro

def guardar_datos(nombre_archivo, datos):
    try:
        with open(nombre_archivo, 'r') as f:
            try:
                data = json.load(f)
            except json.JSONDecodeError:
                data = []
    except FileNotFoundError:
        data = []

    data.append(datos)

    with open(nombre_archivo, 'w') as f:
        json.dump(data, f, indent=4, ensure_ascii=False)

def buscar_datos(nombre_archivo, criterio, valor):
    try:
        with open(nombre_archivo, 'r') as f:
            data = json.load(f)
            resultados = [registro for registro in data if criterio in registro and str(registro[criterio]).lower() == valor.lower()]
            return resultados
    except FileNotFoundError:
        return []

# Ejemplo de uso (puedes comentarlo o eliminarlo para la versión final)
if __name__ == "__main__":
    # Crear un registro
    nuevo_registro = crear_registro(
        nombre="Juan Pérez",
        telefono="123-456-7890",
        email="juan.perez@example.com",
        poblacion="Madrid",
        grupoParroquial="San José",
        unidadPastoral="Centro",
        moderador="Pedro Gómez",
        telModerador="987-654-3210",
        arciprestazgo="Norte",
        telArcipreste="654-123-0987",
        animador="María López",
        telAnimador="321-789-6540"
    )

    # Guardar el registro en data.json
    guardar_datos("data.json", nuevo_registro)

    # Buscar registros por nombre
    resultados = buscar_datos("data.json", "nombre", "Juan Pérez")
    print(f"Resultados de la búsqueda: {resultados}")