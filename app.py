import json
import os
from typing import List, Dict, Optional, Any, Tuple

# Configuración
ARCHIVO_JSON = "data.json"
ENCODING = "utf-8"

# Campos del registro (definidos una sola vez)
CAMPOS_REGISTRO = [
    "id", "nombre", "telefono", "email", "parroquia", "grupoParroquial",
    "UnidadPastoral", "moderador", "telModerador", "arciprestazgo",
    "telArciprestazgo", "arcipreste", "animador", "telAnimador"
]


def _generar_id(datos: List[Dict]) -> int:
    """Genera un ID único autoincremental."""
    if not datos:
        return 1
    return max(registro.get("id", 0) for registro in datos) + 1


def _validar_registro(registro: Dict) -> Tuple[bool, str]:
    """Valida que el registro tenga los campos requeridos."""
    campos_requeridos = ["nombre", "telefono", "parroquia"]

    for campo in campos_requeridos:
        if not registro.get(campo) or not str(registro[campo]).strip():
            return False, f"El campo '{campo}' es obligatorio"

    if "id" in registro and not isinstance(registro["id"], int):
        return False, "El campo 'id' debe ser un número entero"

    return True, ""


def crear_registro(**kwargs) -> Dict[str, Any]:
    """
    Crea un nuevo registro con los datos proporcionados.
    Si no se proporciona ID, se genera automáticamente.

    Args:
        nombre: Nombre de la persona
        telefono: Teléfono de contacto
        email: Correo electrónico
        parroquia: Nombre de la parroquia (antes poblacion)
        grupoParroquial: Grupo parroquial al que pertenece
        UnidadPastoral: Unidad pastoral
        moderador: Nombre del moderador
        telModerador: Teléfono del moderador
        arciprestazgo: Nombre del arciprestazgo
        telArciprestazgo: Teléfono del arcipreste
        arcipreste: Nombre del arcipreste
        animador: Nombre del animador
        telAnimador: Teléfono del animador
        id: Identificador único (opcional, autogenerado)

    Returns:
        Diccionario con el registro creado
    """
    # Cargar datos existentes para generar ID si es necesario
    datos = cargar_datos()

    registro = {}
    for campo in CAMPOS_REGISTRO:
        registro[campo] = kwargs.get(campo, "")

    # Generar ID si no se proporcionó
    if not registro.get("id"):
        registro["id"] = _generar_id(datos)

    return registro


def cargar_datos(archivo: str = ARCHIVO_JSON) -> List[Dict]:
    """
    Carga todos los registros del archivo JSON.

    Args:
        archivo: Ruta al archivo JSON

    Returns:
        Lista de registros
    """
    if not os.path.exists(archivo):
        return []

    try:
        with open(archivo, 'r', encoding=ENCODING) as f:
            contenido = f.read().strip()
            if not contenido:
                return []
            return json.loads(contenido)
    except json.JSONDecodeError:
        return []
    except Exception:
        return []


def guardar_datos(registro: Dict, archivo: str = ARCHIVO_JSON) -> tuple[bool, str]:
    """
    Guarda un nuevo registro en el archivo JSON.

    Args:
        registro: Diccionario con los datos a guardar
        archivo: Ruta al archivo JSON

    Returns:
        Tupla (éxito, mensaje)
    """
    # Validar el registro
    valido, mensaje = _validar_registro(registro)
    if not valido:
        return False, mensaje

    # Cargar datos existentes
    datos = cargar_datos(archivo)

    # Verificar ID único
    if any(d.get("id") == registro["id"] for d in datos):
        return False, f"El ID {registro['id']} ya existe"

    # Agregar y guardar
    datos.append(registro)

    try:
        with open(archivo, 'w', encoding=ENCODING) as f:
            json.dump(datos, f, indent=4, ensure_ascii=False)
        return True, "Registro guardado correctamente"
    except PermissionError:
        return False, f"Sin permisos para escribir en {archivo}"
    except Exception as e:
        return False, f"Error al guardar: {str(e)}"


def buscar_datos(criterio: str, valor: str, archivo: str = ARCHIVO_JSON) -> List[Dict]:
    """
    Busca registros por un criterio (búsqueda parcial, insensible a mayúsculas).

    Args:
        criterio: Nombre del campo a buscar
        valor: Valor a buscar
        archivo: Ruta al archivo JSON

    Returns:
        Lista de registros coincidentes
    """
    datos = cargar_datos(archivo)

    if not valor or not criterio:
        return datos

    valor_lower = str(valor).lower()

    return [
        registro for registro in datos
        if criterio in registro and valor_lower in str(registro[criterio]).lower()
    ]


def buscar_por_id(registro_id: int, archivo: str = ARCHIVO_JSON) -> Optional[Dict]:
    """
    Busca un registro por su ID.

    Args:
        registro_id: ID del registro a buscar
        archivo: Ruta al archivo JSON

    Returns:
        El registro encontrado o None
    """
    datos = cargar_datos(archivo)
    return next((r for r in datos if r.get("id") == registro_id), None)


def actualizar_registro(registro_id: int, nuevos_datos: Dict, archivo: str = ARCHIVO_JSON) -> tuple[bool, str]:
    """
    Actualiza un registro existente.

    Args:
        registro_id: ID del registro a actualizar
        nuevos_datos: Diccionario con los nuevos valores
        archivo: Ruta al archivo JSON

    Returns:
        Tupla (éxito, mensaje)
    """
    datos = cargar_datos(archivo)

    for i, registro in enumerate(datos):
        if registro.get("id") == registro_id:
            # Actualizar campos permitidos (excepto id)
            for campo, valor in nuevos_datos.items():
                if campo != "id" and campo in CAMPOS_REGISTRO:
                    datos[i][campo] = valor

            try:
                with open(archivo, 'w', encoding=ENCODING) as f:
                    json.dump(datos, f, indent=4, ensure_ascii=False)
                return True, "Registro actualizado correctamente"
            except Exception as e:
                return False, f"Error al actualizar: {str(e)}"

    return False, f"No se encontró el registro con ID {registro_id}"


def eliminar_registro(registro_id: int, archivo: str = ARCHIVO_JSON) -> tuple[bool, str]:
    """
    Elimina un registro por su ID.

    Args:
        registro_id: ID del registro a eliminar
        archivo: Ruta al archivo JSON

    Returns:
        Tupla (éxito, mensaje)
    """
    datos = cargar_datos(archivo)
    datos_filtrados = [r for r in datos if r.get("id") != registro_id]

    if len(datos_filtrados) == len(datos):
        return False, f"No se encontró el registro con ID {registro_id}"

    try:
        with open(archivo, 'w', encoding=ENCODING) as f:
            json.dump(datos_filtrados, f, indent=4, ensure_ascii=False)
        return True, "Registro eliminado correctamente"
    except Exception as e:
        return False, f"Error al eliminar: {str(e)}"


def obtener_estadisticas(archivo: str = ARCHIVO_JSON) -> Dict:
    """
    Obtiene estadísticas de los datos.

    Args:
        archivo: Ruta al archivo JSON

    Returns:
        Diccionario con estadísticas
    """
    datos = cargar_datos(archivo)

    if not datos:
        return {"total": 0, "parroquias": [], "arciprestazgos": []}

    parroquias = list(set(str(r.get("parroquia", "")) for r in datos if r.get("parroquia")))
    arciprestazgos = list(set(str(r.get("arciprestazgo", "")) for r in datos if r.get("arciprestazgo")))

    return {
        "total": len(datos),
        "parroquias": sorted(parroquias),
        "arciprestazgos": sorted(arciprestazgos),
        "total_parroquias": len(parroquias),
        "total_arciprestazgos": len(arciprestazgos)
    }


# Ejemplo de uso (comentar o eliminar en producción)
if __name__ == "__main__":
    # Crear un registro de ejemplo
    nuevo = crear_registro(
        nombre="Juan Pérez",
        telefono="123-456-7890",
        email="juan.perez@example.com",
        parroquia="San José",  # Ahora usa 'parroquia' en lugar de 'poblacion'
        grupoParroquial="Grupo Juvenil",
        UnidadPastoral="Centro",
        moderador="Pedro Gómez",
        telModerador="987-654-3210",
        arciprestazgo="Norte",
        telArciprestazgo="654-123-0987",
        arcipreste="Don Miguel",
        animador="María López",
        telAnimador="321-789-6540"
    )

    print(f"Registro creado: {nuevo}")

    # Guardar el registro
    exito, mensaje = guardar_datos(nuevo)
    print(f"Resultado: {mensaje}")

    # Buscar registros
    resultados = buscar_datos("parroquia", "san")  # Búsqueda parcial
    print(f"\nBúsqueda 'san': {len(resultados)} resultados")
    for r in resultados[:3]:  # Mostrar primeros 3
        print(f"  - {r.get('nombre')} ({r.get('parroquia')})")

    # Estadísticas
    stats = obtener_estadisticas()
    print(f"\nEstadísticas: {stats['total']} registros totales")
