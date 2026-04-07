import json
import pandas as pd
import os
from typing import List, Dict, Optional
from app import cargar_datos, ARCHIVO_JSON

# Archivos por defecto
ARCHIVO_CSV = "archivo.csv"
ENCODING = "utf-8"


def json_a_csv(
    archivo_json: str = ARCHIVO_JSON,
    archivo_csv: str = ARCHIVO_CSV,
    encoding: str = ENCODING
) -> tuple[bool, str]:
    """
    Convierte un archivo JSON a CSV.

    Args:
        archivo_json: Ruta al archivo JSON de entrada
        archivo_csv: Ruta al archivo CSV de salida
        encoding: Codificación de caracteres

    Returns:
        Tupla (éxito, mensaje)
    """
    try:
        # Usar la función centralizada de app.py
        datos = cargar_datos(archivo_json)

        if not datos:
            return False, f"No hay datos en {archivo_json} o el archivo no existe"

        # Convertir a DataFrame
        df = pd.DataFrame(datos)

        # Guardar como CSV con codificación UTF-8 y BOM para Excel
        df.to_csv(archivo_csv, index=False, encoding='utf-8-sig')

        return True, f"Convertido exitosamente: {len(datos)} registros a {archivo_csv}"

    except Exception as e:
        return False, f"Error al convertir: {str(e)}"


def csv_a_json(
    archivo_csv: str = ARCHIVO_CSV,
    archivo_json: str = ARCHIVO_JSON,
    encoding: str = ENCODING
) -> tuple[bool, str]:
    """
    Convierte un archivo CSV a JSON, agregando los registros al archivo existente.

    Args:
        archivo_csv: Ruta al archivo CSV de entrada
        archivo_json: Ruta al archivo JSON de salida
        encoding: Codificación de caracteres

    Returns:
        Tupla (éxito, mensaje)
    """
    try:
        if not os.path.exists(archivo_csv):
            return False, f"El archivo {archivo_csv} no existe"

        # Leer CSV
        df = pd.read_csv(archivo_csv, encoding=encoding)

        # Convertir a lista de diccionarios
        nuevos_registros = df.to_dict('records')

        # Cargar datos existentes
        datos_existentes = cargar_datos(archivo_json)

        # Combinar datos (evitando duplicados por ID si existe)
        ids_existentes = {r.get('id') for r in datos_existentes if 'id' in r}
        registros_agregados = 0

        for registro in nuevos_registros:
            if 'id' not in registro or registro['id'] not in ids_existentes:
                datos_existentes.append(registro)
                registros_agregados += 1

        # Guardar combinado
        with open(archivo_json, 'w', encoding=encoding) as f:
            json.dump(datos_existentes, f, indent=4, ensure_ascii=False)

        return True, f"Importados {registros_agregados} registros nuevos (Total: {len(datos_existentes)})"

    except Exception as e:
        return False, f"Error al importar: {str(e)}"


def exportar_por_parroquia(
    parroquia: str,
    archivo_salida: str = None,
    formato: str = "json"
) -> tuple[bool, str]:
    """
    Exporta registros filtrados por parroquia a un archivo.

    Args:
        parroquia: Nombre de la parroquia a filtrar
        archivo_salida: Ruta del archivo de salida (opcional)
        formato: 'json' o 'csv'

    Returns:
        Tupla (éxito, mensaje)
    """
    try:
        from app import buscar_datos

        resultados = buscar_datos("parroquia", parroquia, ARCHIVO_JSON)

        if not resultados:
            return False, f"No se encontraron registros para la parroquia: {parroquia}"

        if archivo_salida is None:
            archivo_salida = f"parroquia_{parroquia.replace(' ', '_').lower()}.{formato}"

        if formato.lower() == "json":
            with open(archivo_salida, 'w', encoding=ENCODING) as f:
                json.dump(resultados, f, indent=4, ensure_ascii=False)
        elif formato.lower() == "csv":
            df = pd.DataFrame(resultados)
            df.to_csv(archivo_salida, index=False, encoding='utf-8-sig')
        else:
            return False, "Formato no soportado. Use 'json' o 'csv'"

        return True, f"Exportados {len(resultados)} registros a {archivo_salida}"

    except Exception as e:
        return False, f"Error al exportar: {str(e)}"


def obtener_resumen_datos(archivo_json: str = ARCHIVO_JSON) -> Dict:
    """
    Obtiene un resumen detallado de los datos.

    Args:
        archivo_json: Ruta al archivo JSON

    Returns:
        Diccionario con información del resumen
    """
    datos = cargar_datos(archivo_json)

    if not datos:
        return {
            "total_registros": 0,
            "campos": [],
            "parroquias_unicas": [],
            "arciprestazgos_unicos": []
        }

    # Obtener todos los campos presentes
    campos = set()
    for registro in datos:
        campos.update(registro.keys())

    # Contar por parroquia
    parroquias_count = {}
    arciprestazgos_count = {}

    for registro in datos:
        parroquia = registro.get("parroquia", "Sin parroquia")
        parroquias_count[parroquia] = parroquias_count.get(parroquia, 0) + 1

        arciprestazgo = registro.get("arciprestazgo", "Sin arciprestazgo")
        arciprestazgos_count[arciprestazgo] = arciprestazgos_count.get(arciprestazgo, 0) + 1

    return {
        "total_registros": len(datos),
        "campos": sorted(list(campos)),
        "parroquias_unicas": len(parroquias_count),
        "arciprestazgos_unicos": len(arciprestazgos_count),
        "registros_por_parroquia": parroquias_count,
        "registros_por_arciprestazgo": arciprestazgos_count
    }


def validar_datos(archivo_json: str = ARCHIVO_JSON) -> tuple[bool, List[str]]:
    """
    Valida la integridad de los datos en el archivo JSON.

    Args:
        archivo_json: Ruta al archivo JSON

    Returns:
        Tupla (es_valido, lista_de_errores)
    """
    datos = cargar_datos(archivo_json)
    errores = []

    if not datos:
        return False, ["No hay datos para validar"]

    ids_vistos = set()

    for i, registro in enumerate(datos):
        # Verificar ID único
        if "id" in registro:
            if registro["id"] in ids_vistos:
                errores.append(f"Registro {i}: ID duplicado ({registro['id']})")
            ids_vistos.add(registro["id"])
        else:
            errores.append(f"Registro {i}: Falta el campo 'id'")

        # Verificar campos obligatorios
        campos_obligatorios = ["nombre", "telefono", "parroquia"]
        for campo in campos_obligatorios:
            if campo not in registro or not str(registro[campo]).strip():
                errores.append(f"Registro {i} (ID:{registro.get('id', '?')}): Falta o está vacío '{campo}'")

    return len(errores) == 0, errores


# ==== EJECUCIÓN COMO SCRIPT ====
if __name__ == "__main__":
    import sys

    # Si se ejecuta directamente, mostrar menú de opciones
    print("=" * 50)
    print("HERRAMIENTAS BARMON - Gestión de Datos Parroquiales")
    print("=" * 50)
    print()

    print("Opciones disponibles:")
    print("1. Convertir JSON a CSV")
    print("2. Convertir CSV a JSON")
    print("3. Exportar por parroquia")
    print("4. Mostrar resumen de datos")
    print("5. Validar datos")
    print()

    # Ejecutar conversión JSON a CSV por defecto
    print("Ejecutando conversión JSON a CSV por defecto...")
    exito, mensaje = json_a_csv()
    print(f"\nResultado: {mensaje}")

    # Mostrar resumen
    print("\n" + "=" * 50)
    print("RESUMEN DE DATOS")
    print("=" * 50)

    resumen = obtener_resumen_datos()
    print(f"Total de registros: {resumen['total_registros']}")
    print(f"Campos presentes: {', '.join(resumen['campos'])}")
    print(f"Parroquias únicas: {resumen['parroquias_unicas']}")
    print(f"Arciprestazgos únicos: {resumen['arciprestazgos_unicos']}")

    if resumen['registros_por_parroquia']:
        print("\nRegistros por parroquia:")
        for parroquia, count in sorted(resumen['registros_por_parroquia'].items()):
            print(f"  - {parroquia}: {count}")
