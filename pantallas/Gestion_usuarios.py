import customtkinter as ctk
from tkinter import ttk, messagebox
from pantallas.api.usuario import obtener_usuarios, eliminar_usuario
from pantallas.Crear_Usuario import CrearUsuarioView


class GestionUsuariosView(ctk.CTkFrame):

    def __init__(self, parent, token, callback_volver):
        super().__init__(parent)

        self.token = token
        self.callback_volver = callback_volver

        self.pack(fill="both", expand=True)

        # Contenedor dinámico
        self.container = ctk.CTkFrame(self, fg_color="transparent")
        self.container.pack(fill="both", expand=True)

        self.mostrar_tabla()

    # =====================================================
    # LIMPIAR CONTENEDOR
    # =====================================================
    def limpiar_container(self):
        for widget in self.container.winfo_children():
            widget.destroy()

    # =====================================================
    # MOSTRAR TABLA PRINCIPAL
    # =====================================================
    def mostrar_tabla(self):

        self.limpiar_container()

        # ================= HEADER =================
        header = ctk.CTkFrame(self.container)
        header.pack(fill="x", padx=20, pady=20)

        ctk.CTkLabel(
            header,
            text="👥 Gestión de Usuarios",
            font=ctk.CTkFont(size=20, weight="bold")
        ).pack(side="left")

        botones = ctk.CTkFrame(header, fg_color="transparent")
        botones.pack(side="right")

        ctk.CTkButton(
            botones,
            text="+ Crear Usuario",
            fg_color="#F87C63",
            hover_color="#F4320B",
            command=self.abrir_crear
        ).pack(side="left", padx=10)

        ctk.CTkButton(
            botones,
            text="← Volver",
            command=self.callback_volver
        ).pack(side="left")

        # ================= BUSCADOR =================
        self.entry_buscar = ctk.CTkEntry(
            self.container,
            placeholder_text="Buscar usuario..."
        )
        self.entry_buscar.pack(fill="x", padx=20, pady=(0, 10))
        self.entry_buscar.bind("<KeyRelease>", self.filtrar_usuarios)

        # ================= TABLA =================
        self.tree = ttk.Treeview(
            self.container,
            columns=("id", "usuario", "nombre", "correo", "rol"),
            show="headings"
        )

        self.tree.heading("id", text="ID")
        self.tree.heading("usuario", text="Usuario")
        self.tree.heading("nombre", text="Nombre Completo")
        self.tree.heading("correo", text="Correo")
        self.tree.heading("rol", text="Rol")

        self.tree.column("id", width=50)
        self.tree.column("usuario", width=120)
        self.tree.column("nombre", width=200)
        self.tree.column("correo", width=200)
        self.tree.column("rol", width=100)

        self.tree.pack(fill="both", expand=True, padx=20, pady=(0, 10))

        # ================= BOTONES ACCIONES =================
        acciones = ctk.CTkFrame(self.container, fg_color="transparent")
        acciones.pack(pady=10)

        ctk.CTkButton(
            acciones,
            text="✏ Editar",
            command=self.editar_seleccionado
        ).pack(side="left", padx=10)

        ctk.CTkButton(
            acciones,
            text="🗑 Eliminar",
            fg_color="#C0392B",
            hover_color="#922B21",
            command=self.eliminar_seleccionado
        ).pack(side="left", padx=10)

        self.cargar_usuarios()

    # =====================================================
    # CARGAR USUARIOS
    # =====================================================
    def cargar_usuarios(self):

        self.lista_usuarios = obtener_usuarios(self.token)

        self.tree.delete(*self.tree.get_children())

        for user in self.lista_usuarios:
            self.tree.insert(
                "",
                "end",
                values=(
                    user["Usuario_ID"],
                    user["Nombre_Usuario"],
                    user["Nombre_Completo"],
                    user["Correo"],
                    user["Rol"]
                )
            )

    # =====================================================
    # FILTRAR USUARIOS
    # =====================================================
    def filtrar_usuarios(self, event):

        texto = self.entry_buscar.get().lower()

        self.tree.delete(*self.tree.get_children())

        for user in self.lista_usuarios:
            if (
                texto in user["Nombre_Usuario"].lower()
                or texto in user["Nombre_Completo"].lower()
                or texto in user["Correo"].lower()
            ):
                self.tree.insert(
                    "",
                    "end",
                    values=(
                        user["Usuario_ID"],
                        user["Nombre_Usuario"],
                        user["Nombre_Completo"],
                        user["Correo"],
                        user["Rol"]
                    )
                )

    # =====================================================
    # ABRIR CREAR
    # =====================================================
    def abrir_crear(self):

        self.limpiar_container()

        CrearUsuarioView(
            parent=self.container,
            usuarios=self.lista_usuarios,
            callback_volver=self.mostrar_tabla
        )

    # =====================================================
    # EDITAR SELECCIONADO
    # =====================================================
    def editar_seleccionado(self):

        seleccionado = self.tree.focus()

        if not seleccionado:
            messagebox.showwarning("Aviso", "Seleccione un usuario")
            return

        datos = self.tree.item(seleccionado)["values"]

        usuario = {
            "Usuario_ID": datos[0],
            "Nombre_Usuario": datos[1],
            "Nombre_Completo": datos[2],
            "Correo": datos[3],
            "Rol": datos[4]
        }

        self.limpiar_container()

        CrearUsuarioView(
            parent=self.container,
            usuarios=self.lista_usuarios,
            callback_volver=self.mostrar_tabla,
            usuario=usuario
        )

    # =====================================================
    # ELIMINAR SELECCIONADO
    # =====================================================
    def eliminar_seleccionado(self):

        seleccionado = self.tree.focus()

        if not seleccionado:
            messagebox.showwarning("Aviso", "Seleccione un usuario")
            return

        datos = self.tree.item(seleccionado)["values"]
        usuario_id = datos[0]
        nombre = datos[1]

        confirmacion = messagebox.askyesno(
            "Confirmar",
            f"¿Seguro que deseas eliminar el usuario '{nombre}'?"
        )

        if confirmacion:
            eliminar_usuario(usuario_id)
            self.cargar_usuarios()