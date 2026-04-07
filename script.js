document.addEventListener("DOMContentLoaded", () => {
    cargarRegistros();

    document.getElementById("registroForm").addEventListener("submit", (event) => {
        event.preventDefault();
        agregarRegistro();
    });
});

// Función para cargar los registros desde `data.json`
function cargarRegistros() {
    fetch("data.json")
        .then(response => response.json())
        .then(data => {
            const tabla = document.getElementById("tablaRegistros");
            tabla.innerHTML = "";
            data.forEach(registro => {
                let fila = `<tr>
                    <td>${registro.nombre}</td>
                    <td>${registro.telefono}</td>
                    <td>${registro.email}</td>
                </tr>`;
                tabla.innerHTML += fila;
            });
        })
        .catch(error => console.error("Error al cargar registros:", error));
}

// Función para agregar un nuevo registro
function agregarRegistro() {
    let nuevoRegistro = {
        nombre: document.getElementById("nombre").value,
        telefono: document.getElementById("telefono").value,
        email: document.getElementById("email").value
    };

    fetch("data.json")
        .then(response => response.json())
        .then(data => {
            data.push(nuevoRegistro);

            fetch("data.json", {
                method: "PUT",
                headers: { "Content-Type": "application/json" },
                body: JSON.stringify(data, null, 4)
            })
            .then(() => {
                cargarRegistros();
                document.getElementById("registroForm").reset();
            })
            .catch(error => console.error("Error al guardar registros:", error));
        })
        .catch(error => console.error("Error al obtener registros:", error));
}