import customtkinter as ctk
import customtkinter as ctk
from pantallas.Gestion_usuarios import GestionUsuariosView
from pantallas.api.tarea_api import obtener_tareas_usuario
from pantallas.Crear_Usuario import CrearUsuarioView



class PerfilView(ctk.CTkFrame):
    def __init__(self, parent, usuario, token):
        super().__init__(parent)
        self.usuario = usuario
        self.token = token    
        
        self.pack(fill="both", expand=True)

        self.crear_contenido()

    def abrir_gestion_usuarios(self):
        self.pack_forget()        

        GestionUsuariosView(
            parent=self.master,
            token=self.token,
            callback_volver=self.volver_a_perfil
        )

    def abrir_crear_usuario(self):
        self.pack_forget()

        CrearUsuarioView(
            parent=self.master,
            usuarios=[],  # aquí puedes pasar la lista real si la tienes
            callback_volver=self.volver_a_perfil
        )

    def volver_a_perfil(self):
        self.pack(fill="both", expand=True) 

    # =========================
    # HEADER (REDONDEADO)
    # =========================
    def crear_header(self):
        card = ctk.CTkFrame(self, corner_radius=15)
        card.pack(fill="x", pady=(0, 20), padx=20)

        # 🔹 Contenedor superior (para alinear izquierda y derecha)
        top_frame = ctk.CTkFrame(card, fg_color="transparent")
        top_frame.pack(fill="x", padx=15, pady=(10, 5))

        # 👤 Nombre usuario (izquierda)
        ctk.CTkLabel(
            top_frame,
            text=f"👤 {self.usuario['Nombre_Usuario']}",
            font=("Arial", 20, "bold")
        ).pack(side="left")

        # 🔐 Botón solo si es ADM
        if self.usuario.get("Rol") == "Adm":
            ctk.CTkButton(
                top_frame,
                text="⚙ Gestionar Usuarios",
                fg_color="#F87C63",
                hover_color="#F4320B",
                command=self.abrir_gestion_usuarios
            ).pack(side="right")

        # Nombre completo
        ctk.CTkLabel(
            card,
            text=self.usuario["Nombre_Completo"],
            font=("Arial", 16)
        ).pack(anchor="w", padx=15)

        # Correo
        ctk.CTkLabel(
            card,
            text=self.usuario["Correo"],
            text_color="gray"
        ).pack(anchor="w", padx=15, pady=(0, 10))

    # =========================
    # CONTENIDO
    # =========================
    def crear_contenido(self):
        self.crear_header()

        try:
            proyectos = obtener_tareas_usuario(
                Usuario_ID=self.usuario["Usuario_ID"]
            )

            if not proyectos:
                self.mostrar_sin_proyectos()
            else:
                self.mostrar_proyectos(proyectos)

        except Exception as e:
            self.mostrar_error(str(e))

    # =========================
    # PROYECTOS (CARD CUADRADA)
    # =========================
    def mostrar_proyectos(self, proyectos):
        for proyecto in proyectos:
            card = ctk.CTkFrame(
                self,
                corner_radius=0,
                fg_color="#ffffff",
                border_width=1,
                border_color="#dcdcdc"
            )
            card.pack(fill="x", padx=20, pady=12)

            # Header del proyecto
            header = ctk.CTkFrame(card, corner_radius=0, fg_color="#f5f5f5")
            header.pack(fill="x")

            ctk.CTkLabel(
                header,
                text=f"📁 {proyecto.get('Nombre_Proyecto', 'Proyecto sin nombre')}",
                font=ctk.CTkFont(size=15, weight="bold")
            ).pack(anchor="w", padx=15, pady=10)

            cuerpo = ctk.CTkFrame(card, corner_radius=0, fg_color="transparent")
            cuerpo.pack(fill="x", pady=5)

            tareas = proyecto.get("Tareas", [])

            if not tareas:
                ctk.CTkLabel(
                    cuerpo,
                    text="Sin tareas asignadas",
                    text_color="gray"
                ).pack(anchor="w", padx=15, pady=10)
            else:
                for tarea in tareas:
                    self.crear_tarjeta_tarea(cuerpo, tarea)

    # =========================
    # TAREA (CARD CUADRADA)
    # =========================
    def crear_tarjeta_tarea(self, parent, tarea):
        card = ctk.CTkFrame(
            parent,
            corner_radius=0,
            fg_color="#fafafa",
            border_width=1,
            border_color="#e0e0e0"
        )
        card.pack(fill="x", padx=15, pady=8)

        card.grid_columnconfigure(0, weight=1)

        # Nombre
        ctk.CTkLabel(
            card,
            text=tarea["Nombre_Tarea"],
            font=ctk.CTkFont(size=14, weight="bold")
        ).grid(row=0, column=0, sticky="w", padx=15, pady=(10, 2))

        # Estado / prioridad
        ctk.CTkLabel(
            card,
            text=f"Estado: {tarea['Estado_Tarea']}   |   Prioridad: {tarea['Prioridad']}",
            text_color="gray"
        ).grid(row=1, column=0, sticky="w", padx=15)

        # Fecha
        fecha = tarea.get("Fecha_Vencimiento", "Sin fecha")
        ctk.CTkLabel(
            card,
            text=f"📅 Vence: {fecha}",            
            text_color="#555"
        ).grid(row=2, column=0, sticky="w", padx=15, pady=(2, 10))

    # =========================
    # ESTADOS
    # =========================
    def mostrar_sin_proyectos(self):
        ctk.CTkLabel(
            self,
            text="📭 No tienes proyectos asignados",
            text_color="gray",
            font=ctk.CTkFont(size=14)
        ).pack(pady=40)

    def mostrar_error(self, mensaje):
        ctk.CTkLabel(
            self,
            text="❌ Error al cargar el perfil",
            text_color="red",
            font=ctk.CTkFont(size=14, weight="bold")
        ).pack(pady=(30, 5))

        ctk.CTkLabel(
            self,
            text=mensaje,
            text_color="gray"
        ).pack()
