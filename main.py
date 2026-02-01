from tkinter import messagebox
import customtkinter as ctk
from pantallas.AsignarTareaView import AsignarTareaView
from pantallas.PerfilView import PerfilView 
from pantallas.Crear_Tarea import CrearTareaView
from pantallas.Crear_Usuario import CrearUsuarioView
from pantallas.api.Servicios.ApiService import ApiService
from pantallas.api.usuario import obtener_usuarios
from pantallas.api.proyectos_api import obtener_proyectos
from pantallas.proyecto_view import ProyectosView
from pantallas.TareasView import Tareas_View
from pantallas.LoginView import LoginView

# Configuración global
ctk.set_appearance_mode("light")
ctk.set_default_color_theme("green")


class MainView(ctk.CTk):

    def __init__(self):
        super().__init__()

        self.title("Gestor Académico de Proyectos")
        self.geometry("900x600")
        self.minsize(900, 600)        
        self.iconbitmap("pantallas/recursos/Universidad.ico")

        # Lista central de proyectos
        self.proyectos = []

        # Lista de usuarios
        self.usuarios = []

        self.token = None

        self.proyecto_actual = None

        self.usuario_actual = None

        # Grid principal
        self.grid_columnconfigure(1, weight=1)
        self.grid_rowconfigure(0, weight=1)

        self.create_content()

        self.show_login()

    def login_ok(self,token ,usuario):

        self.token = token
        self.usuario_actual = usuario

        ApiService.set_token(token)
        # # 🔹 Cargar datos ahora sí
        self.proyectos = obtener_proyectos()
        self.usuarios = obtener_usuarios(token)        

        self.create_sidebar()        
        self.show_home()
        

    def abrir_proyecto(self, proyecto):
        self.proyecto_actual = proyecto
        self.show_tareas(proyecto)

    def create_sidebar(self):
        self.sidebar = ctk.CTkFrame(self, width=200, corner_radius=0,fg_color="#FCC6BB")
        self.sidebar.grid(row=0, column=0, sticky="ns")

        self.sidebar.grid_rowconfigure(5, weight=1)

        title = ctk.CTkLabel(
            self.sidebar,
            text="🎓 Proyectos\nAcadémicos",
            font=ctk.CTkFont(size=18, weight="bold")
        )
        title.grid(row=0, column=0, padx=20, pady=(20, 30))

        self.btn_proyectos = ctk.CTkButton(
            self.sidebar, text="📁 Proyectos",
            command=self.show_proyectos,
            fg_color="#F87C63",
            hover_color="#F4320B"
        )
        self.btn_proyectos.grid(row=3, column=0, padx=20, pady=10)        

        self.btn_reportes = ctk.CTkButton(
            self.sidebar, text="📊 Reportes",
            command=self.show_reportes,
            fg_color="#F87C63",
            hover_color="#F4320B"
        )
        self.btn_reportes.grid(row=2, column=0, padx=20, pady=10)

        ctk.CTkButton(
            self.sidebar,
            text="🚪 Cerrar sesión",
            fg_color="#b02a2a",
            hover_color="#8f1f1f",
            command=self.logout
        ).grid(row=6, column=0, padx=20, pady=20)

        self.btn_perfil = ctk.CTkButton(
            self.sidebar, text="👤 Perfil",
            command=self.show_perfil,
            fg_color="#F87C63",
            hover_color="#F4320B"
        )
        self.btn_perfil.grid(row=1, column=0, padx=20, pady=10)

    def create_content(self):
        self.content = ctk.CTkFrame(self)
        self.content.grid(row=0, column=1, sticky="nsew")

        self.show_proyectos()

    def clear_content(self):
        for widget in self.content.winfo_children():
            widget.destroy()

    def logout(self):
        self.usuario_actual = None
        self.token = None

        self.sidebar.destroy()
        self.sidebar = None

        self.show_login()

    def login_success(self, token):
        self.token = token
        self.show_proyectos()

    # ================= VISTAS =================

    def show_home(self):
        self.clear_content()

        title = ctk.CTkLabel(
            self.content,
            text="Bienvenido al Gestor Académico",
            font=ctk.CTkFont(size=24, weight="bold")
        )
        title.pack(pady=40)

        subtitle = ctk.CTkLabel(
            self.content,
            text="Organiza proyectos universitarios y evidencia el trabajo en equipo",
            font=ctk.CTkFont(size=14)
        )
        subtitle.pack(pady=10)

    def show_proyectos(self):
        self.clear_content()

        ProyectosView(
            parent=self.content,       
            proyectos = self.proyectos,
            show_tareas_callback=self.show_tareas
        )  

    def show_reportes(self):
        self.clear_content()

        title = ctk.CTkLabel(
            self.content,
            text="📊 Reportes de Participación",
            font=ctk.CTkFont(size=22, weight="bold")
        )
        title.pack(pady=20)

    def show_perfil(self):
        self.clear_content()

        try:            
            # 🖼️ Creamos la vista
            PerfilView(
                parent=self.content,
                usuario=self.usuario_actual,
                token=self.token                
            )

        except Exception as e:
            messagebox.showerror(
                "Error",
                f"No se pudo cargar el perfil\n\n{str(e)}"
            )
        

    def show_asignar_tarea(self, proyecto, tarea):
        self.clear_content()       

        AsignarTareaView(
            parent=self.content,
            usuarios=self.usuarios,
            tarea=tarea,
            callback_volver=lambda: self.show_tareas(proyecto)
        )

    def show_tareas(self, proyecto,tarea=None):
        self.clear_content()
        Tareas_View(
            parent=self.content,
            proyecto=proyecto,
            proyectos=self.proyectos,
            usuarios=self.usuarios,   # 👈 clave
            callback_volver=self.show_proyectos,
            callback_crear_tarea=self.crear_tarea,
            callback_asignar_tarea=self.show_asignar_tarea,
            tarea=tarea
        )

    def show_login(self):
        self.clear_content()

        LoginView(
            parent=self.content,
            callback_login_ok=self.login_ok,
            callback_registro=self.show_registro
        )

    def show_registro(self):
        self.clear_content()

        CrearUsuarioView(
            parent=self.content,
            usuarios=self.usuarios,
            callback_volver=self.show_login
        )

    def crear_tarea(self, proyecto):
        self.clear_content()

        CrearTareaView(
            parent=self.content,
            proyecto=proyecto,
            proyectos=self.proyectos,
            callback_volver=lambda: self.show_tareas(proyecto)
            # 👈 NO pasas tarea (es nueva)
        )

if __name__ == "__main__":
    app = MainView()
    app.mainloop()
