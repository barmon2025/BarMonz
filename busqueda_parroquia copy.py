import json
import tkinter as tk
from tkinter import ttk, messagebox

class InterfazBusqueda:
    def __init__(self, root):
        self.root = root
        self.root.title("Búsqueda y Gestión de Parroquias")
        self.root.geometry("1000x700")  # Ventana grande
        self.root.configure(bg="#e6f3fa")  # Fondo azul claro cálido

        # Estilo para widgets
        self.style = ttk.Style()
        self.style.configure("TButton", font=("Helvetica", 14), padding=12, background="#4a90e2")
        self.style.configure("TLabel", font=("Helvetica", 14), background="#e6f3fa")
        self.style.configure("TEntry", font=("Helvetica", 14))
        self.style.configure("Treeview.Heading", font=("Helvetica", 14, "bold"))
        self.style.configure("Treeview", font=("Helvetica", 14), rowheight=35)  # Tamaño de letra 14

        # Contenedor principal
        self.frame = ttk.Frame(root, padding=30)
        self.frame.pack(fill="both", expand=True)

        # Título
        self.titulo = ttk.Label(self.frame, text="Sistema de Búsqueda y Gestión de Parroquias", 
                                font=("Helvetica", 20, "bold"), foreground="#2c3e50")
        self.titulo.pack(pady=20)

        # Etiqueta y campo de entrada para búsqueda
        self.label = ttk.Label(self.frame, text="Ingrese el nombre de la parroquia:")
        self.label.pack(pady=10)

        self.entry = ttk.Entry(self.frame, width=40)
        self.entry.insert(0, "Ej: Graus")  # Placeholder
        self.entry.bind("<FocusIn>", self.clear_placeholder)
        self.entry.bind("<FocusOut>", self.add_placeholder)
        self.entry.pack(pady=15)

        # Contenedor para botones
        self.boton_frame = ttk.Frame(self.frame)
        self.boton_frame.pack(pady=15)

        # Botón de búsqueda
        self.boton_buscar = ttk.Button(self.boton_frame, text="Buscar", command=self.buscar_parroquia)
        self.boton_buscar.grid(row=0, column=0, padx=10)

        # Botón de limpiar
        self.boton_limpiar = ttk.Button(self.boton_frame, text="Limpiar", command=self.limpiar_busqueda)
        self.boton_limpiar.grid(row=0, column=1, padx=10)

        # Botón para agregar nuevo registro
        self.boton_agregar = ttk.Button(self.boton_frame, text="Agregar Registro", command=self.abrir_formulario_agregar)
        self.boton_agregar.grid(row=0, column=2, padx=10)

        # Tabla para mostrar resultados
        self.tree = ttk.Treeview(self.frame, columns=(
            "ID", "Nombre", "Teléfono", "Email", "Parroquia", "Grupo", "Unidad", "Moderador", "TelMod", 
            "Arciprestazgo", "TelArc", "Animador", "TelAni"), show="headings", height=15)
        
        # Configurar encabezados
        self.tree.heading("ID", text="ID")
        self.tree.heading("Nombre", text="Nombre")
        self.tree.heading("Teléfono", text="Teléfono")
        self.tree.heading("Email", text="Email")
        self.tree.heading("Parroquia", text="Parroquia")
        self.tree.heading("Grupo", text="Grupo Parroquial")
        self.tree.heading("Unidad", text="Unidad Pastoral")
        self.tree.heading("Moderador", text="Moderador")
        self.tree.heading("TelMod", text="Tel. Moderador")
        self.tree.heading("Arciprestazgo", text="Arciprestazgo")
        self.tree.heading("TelArc", text="Tel. Arciprestazgo")
        self.tree.heading("Animador", text="Animador")
        self.tree.heading("TelAni", text="Tel. Animador")

        # Configurar ancho de columnas
        self.tree.column("ID", width=60, anchor="center")
        self.tree.column("Nombre", width=120)
        self.tree.column("Teléfono", width=120)
        self.tree.column("Email", width=180)
        self.tree.column("Parroquia", width=120)
        self.tree.column("Grupo", width=120)
        self.tree.column("Unidad", width=120)
        self.tree.column("Moderador", width=120)
        self.tree.column("TelMod", width=120)
        self.tree.column("Arciprestazgo", width=120)
        self.tree.column("TelArc", width=120)
        self.tree.column("Animador", width=120)
        self.tree.column("TelAni", width=120)

        # Barra de desplazamiento para la tabla
        self.scrollbar = ttk.Scrollbar(self.frame, orient="vertical", command=self.tree.yview)
        self.tree.configure(yscrollcommand=self.scrollbar.set)
        self.tree.pack(side="left", fill="both", expand=True)
        self.scrollbar.pack(side="right", fill="y")

        # Nombre del archivo JSON
        self.archivo_json = "data.json"

        # Cargar todos los datos al iniciar
        self.cargar_todos_los_datos()

    def clear_placeholder(self, event):
        """Limpia el placeholder cuando el usuario hace clic en el campo."""
        if self.entry.get() == "Ej: Graus":
            self.entry.delete(0, tk.END)

    def add_placeholder(self, event):
        """Restaura el placeholder si el campo está vacío."""
        if not self.entry.get():
            self.entry.insert(0, "Ej: Graus")

    def limpiar_busqueda(self):
        """Limpia el campo de entrada y restaura todos los datos."""
        self.entry.delete(0, tk.END)
        self.entry.insert(0, "Ej: Graus")
        self.cargar_todos_los_datos()

    def cargar_todos_los_datos(self):
        """Carga todos los datos del archivo JSON en la tabla, sin duplicados."""
        try:
            with open(self.archivo_json, 'r') as file:
                datos = json.load(file)

            # Eliminar duplicados basados en todos los campos
            datos_unicos = []
            seen = set()
            for persona in datos:
                persona_tuple = tuple(persona.items())
                if persona_tuple not in seen:
                    seen.add(persona_tuple)
                    datos_unicos.append(persona)

            # Limpiar tabla
            self.tree.delete(*self.tree.get_children())

            # Insertar registros únicos
            for persona in datos_unicos:
                self.tree.insert("", "end", values=(
                    persona['id'],
                    persona['nombre'],
                    persona['telefono'],
                    persona['email'],
                    persona['parroquia'],
                    persona['grupoParroquial'],
                    persona['UnidadPastoral'],
                    persona['moderador'],
                    persona['telModerador'],
                    persona['arciprestazgo'],
                    persona['telArciprestazgo'],
                    persona['animador'],
                    persona['telAnimador']
                ))

        except FileNotFoundError:
            messagebox.showerror("Error", f"No se encontró el archivo {self.archivo_json}")
            self.tree.delete(*self.tree.get_children())
        except json.JSONDecodeError:
            messagebox.showerror("Error", "El archivo JSON no es válido")
            self.tree.delete(*self.tree.get_children())
        except Exception as e:
            messagebox.showerror("Error", f"Ocurrió un error: {str(e)}")
            self.tree.delete(*self.tree.get_children())

    def buscar_parroquia(self):
        """Busca los registros por parroquia y muestra los resultados en la tabla, sin duplicados."""
        parroquia_buscada = self.entry.get().strip()

        # Validar entrada
        if not parroquia_buscada or parroquia_buscada == "Ej: Graus":
            messagebox.showwarning("Entrada inválida", "Por favor, ingrese el nombre de una parroquia.")
            return

        try:
            with open(self.archivo_json, 'r') as file:
                datos = json.load(file)

            # Filtrar registros por parroquia (insensible a mayúsculas/minúsculas)
            resultados = [persona for persona in datos if parroquia_buscada.lower() in persona['parroquia'].lower()]

            # Eliminar duplicados
            resultados_unicos = []
            seen = set()
            for persona in resultados:
                persona_tuple = tuple(persona.items())
                if persona_tuple not in seen:
                    seen.add(persona_tuple)
                    resultados_unicos.append(persona)

            # Limpiar tabla
            self.tree.delete(*self.tree.get_children())

            # Mostrar resultados
            if resultados_unicos:
                for persona in resultados_unicos:
                    self.tree.insert("", "end", values=(
                        persona['id'],
                        persona['nombre'],
                        persona['telefono'],
                        persona['email'],
                        persona['parroquia'],
                        persona['grupoParroquial'],
                        persona['UnidadPastoral'],
                        persona['moderador'],
                        persona['telModerador'],
                        persona['arciprestazgo'],
                        persona['telArciprestazgo'],
                        persona['animador'],
                        persona['telAnimador']
                    ))
            else:
                messagebox.showinfo("Sin resultados", f"No se encontraron registros para la parroquia: {parroquia_buscada}")
                self.cargar_todos_los_datos()

        except FileNotFoundError:
            messagebox.showerror("Error", f"No se encontró el archivo {self.archivo_json}")
            self.tree.delete(*self.tree.get_children())
        except json.JSONDecodeError:
            messagebox.showerror("Error", "El archivo JSON no es válido")
            self.tree.delete(*self.tree.get_children())
        except Exception as e:
            messagebox.showerror("Error", f"Ocurrió un error: {str(e)}")
            self.tree.delete(*self.tree.get_children())

    def abrir_formulario_agregar(self):
        """Abre una ventana para agregar un nuevo registro con scrollbar."""
        self.form_window = tk.Toplevel(self.root)
        self.form_window.title("Agregar Nuevo Registro")
        self.form_window.geometry("600x700")
        self.form_window.configure(bg="#e6f3fa")

        # Crear un Canvas para el formulario
        canvas = tk.Canvas(self.form_window, bg="#e6f3fa")
        canvas.pack(side="left", fill="both", expand=True)

        # Agregar un Scrollbar vertical
        scrollbar = ttk.Scrollbar(self.form_window, orient="vertical", command=canvas.yview)
        scrollbar.pack(side="right", fill="y")

        # Configurar el Canvas para usar el Scrollbar
        canvas.configure(yscrollcommand=scrollbar.set)

        # Frame dentro del Canvas para contener el formulario
        form_frame = ttk.Frame(canvas, padding=20)
        form_frame.configure(style="TFrame")  # Estilo consistente
        canvas.create_window((0, 0), window=form_frame, anchor="nw")

        # Actualizar el área de desplazamiento al cambiar el tamaño del frame
        def configure_canvas(event):
            canvas.configure(scrollregion=canvas.bbox("all"))

        form_frame.bind("<Configure>", configure_canvas)

        # Título del formulario
        ttk.Label(form_frame, text="Nuevo Registro", font=("Helvetica", 18, "bold"), 
                  background="#e6f3fa", foreground="#2c3e50").pack(pady=10)

        # Campos del formulario
        campos = [
            ("ID", "id"),
            ("Nombre", "nombre"),
            ("Teléfono", "telefono"),
            ("Email", "email"),
            ("Parroquia", "parroquia"),
            ("Grupo Parroquial", "grupoParroquial"),
            ("Unidad Pastoral", "UnidadPastoral"),
            ("Moderador", "moderador"),
            ("Tel. Moderador", "telModerador"),
            ("Arciprestazgo", "arciprestazgo"),
            ("Tel. Arciprestazgo", "telArciprestazgo"),
            ("Animador", "animador"),
            ("Tel. Animador", "telAnimador")
        ]

        self.entries = {}
        for label_text, campo in campos:
            ttk.Label(form_frame, text=f"{label_text}:", background="#e6f3fa").pack(anchor="w", pady=2)
            entry = ttk.Entry(form_frame, width=40, font=("Helvetica", 14))
            entry.pack(pady=5)
            self.entries[campo] = entry

        # Botones
        button_frame = ttk.Frame(form_frame)
        button_frame.pack(pady=20)

        ttk.Button(button_frame, text="Guardar", command=self.guardar_registro).grid(row=0, column=0, padx=10)
        ttk.Button(button_frame, text="Cancelar", command=self.form_window.destroy).grid(row=0, column=1, padx=10)

        # Habilitar desplazamiento con la rueda del ratón
        def on_mouse_wheel(event):
            canvas.yview_scroll(-1 * (event.delta // 120), "units")

        canvas.bind_all("<MouseWheel>", on_mouse_wheel)

        # Autocompletar ID con el próximo valor disponible
        try:
            with open(self.archivo_json, 'r') as file:
                datos = json.load(file)
            max_id = max(persona['id'] for persona in datos) if datos else 0
            self.entries["id"].insert(0, str(max_id + 1))
        except FileNotFoundError:
            self.entries["id"].insert(0, "1")
        except json.JSONDecodeError:
            messagebox.showerror("Error", "El archivo JSON no es válido")
            self.entries["id"].insert(0, "1")

    def guardar_registro(self):
        """Guarda el nuevo registro en el archivo JSON de forma persistente."""
        try:
            # Obtener datos del formulario
            nuevo_registro = {}
            for campo, entry in self.entries.items():
                valor = entry.get().strip()
                if campo == "id":
                    if not valor.isdigit():
                        messagebox.showerror("Error", "El ID debe ser un número entero.")
                        return
                    nuevo_registro[campo] = int(valor)
                else:
                    if not valor:
                        messagebox.showerror("Error", f"El campo {campo} no puede estar vacío.")
                        return
                    nuevo_registro[campo] = valor

            # Cargar datos existentes
            try:
                with open(self.archivo_json, 'r') as file:
                    datos = json.load(file)
            except FileNotFoundError:
                datos = []
            except json.JSONDecodeError:
                messagebox.showerror("Error", "El archivo JSON no es válido")
                return

            # Verificar ID único
            if any(persona['id'] == nuevo_registro['id'] for persona in datos):
                messagebox.showerror("Error", "El ID ya existe. Use un ID único.")
                return

            # Agregar nuevo registro a los datos en memoria
            datos.append(nuevo_registro)

            # Guardar los datos actualizados en el archivo JSON
            try:
                with open(self.archivo_json, 'w', encoding='utf-8') as file:
                    json.dump(datos, file, indent=4, ensure_ascii=False)
            except PermissionError:
                messagebox.showerror("Error", "No se tiene permiso para escribir en el archivo data.json.")
                return
            except Exception as e:
                messagebox.showerror("Error", f"Error al escribir en el archivo: {str(e)}")
                return

            # Actualizar la tabla principal
            self.cargar_todos_los_datos()

            # Cerrar formulario y mostrar mensaje
            self.form_window.destroy()
            messagebox.showinfo("Éxito", "Registro agregado y guardado correctamente en data.json.")

        except Exception as e:
            messagebox.showerror("Error", f"Ocurrió un error al guardar: {str(e)}")

# Crear y ejecutar la aplicación
if __name__ == "__main__":
    root = tk.Tk()
    app = InterfazBusqueda(root)
    root.mainloop()