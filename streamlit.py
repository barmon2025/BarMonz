import streamlit as st
import json

# Función para crear un registro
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

# Función para guardar datos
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

# Función para buscar datos
def buscar_datos(nombre_archivo, criterio, valor):
    try:
        with open(nombre_archivo, 'r') as f:
            data = json.load(f)
            resultados = [registro for registro in data if criterio in registro and str(registro[criterio]).lower() == valor.lower()]
            return resultados
    except FileNotFoundError:
        return []

# Interfaz Streamlit
st.set_page_config(page_title="Gestor de Registros", layout="centered")

menu = st.sidebar.selectbox("Menú", ["Buscar Registro", "Crear/Editar Registro"])

if menu == "Buscar Registro":
    st.title("Buscar Registro")
    criterio = st.selectbox("Buscar por:", ["nombre", "telefono", "email", "poblacion"])
    valor = st.text_input(f"Ingresa el valor para buscar por {criterio}:")
    
    if st.button("Buscar"):
        resultados = buscar_datos("data.json", criterio, valor)
        if resultados:
            st.write("Resultados encontrados:")
            for resultado in resultados:
                st.json(resultado)
        else:
            st.write("No se encontraron resultados.")

elif menu == "Crear/Editar Registro":
    st.title("Crear/Editar Registro")
    
    # Entradas de datos
    nombre = st.text_input("Nombre:")
    telefono = st.text_input("Teléfono:")
    email = st.text_input("Email:")
    poblacion = st.text_input("Población:")
    grupoParroquial = st.text_input("Grupo Parroquial:")
    unidadPastoral = st.text_input("Unidad Pastoral:")
    moderador = st.text_input("Moderador:")
    telModerador = st.text_input("Tel. Moderador:")
    arciprestazgo = st.text_input("Arciprestazgo:")
    telArcipreste = st.text_input("Tel. Arcipreste:")
    animador = st.text_input("Animador:")
    telAnimador = st.text_input("Tel. Animador:")
    
    if st.button("Guardar Registro"):
        nuevo_registro = crear_registro(
            nombre, telefono, email, poblacion, grupoParroquial, unidadPastoral,
            moderador, telModerador, arciprestazgo, telArcipreste, animador, telAnimador
        )
        guardar_datos("data.json", nuevo_registro)
        st.success("¡Registro guardado exitosamente!")