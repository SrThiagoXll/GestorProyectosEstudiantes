import customtkinter as ctk
from tkinter import messagebox

from pantallas.api.auth_service import AuthService
from pantallas.api.auth_session import AuthSession
from pantallas.json.usuario_json import validar_login



class LoginView(ctk.CTkFrame):

    def __init__(self, parent, callback_login_ok,callback_registro):
        super().__init__(parent)
        self.parent = parent
        self.callback_login_ok = callback_login_ok
        self.callback_registro = callback_registro        

        self.pack(fill="both", expand=True)

        # FRAME CENTRAL
        center = ctk.CTkFrame(self, width=350, height=420, corner_radius=15)
        center.place(relx=0.5, rely=0.5, anchor="center")

        # TÍTULO
        self.lbl_title = ctk.CTkLabel(
            center,
            text="🔐 Iniciar Sesión",
            font=ctk.CTkFont(size=26, weight="bold")
        )
        self.lbl_title.place(relx=0.5, y=50, anchor="center")

        # ENTRY USUARIO
        self.entry_usuario = ctk.CTkEntry(
            center,
            placeholder_text="Usuario",
            width=280,
            height=40,
            corner_radius=8
        )
        self.entry_usuario.place(relx=0.5, y=120, anchor="center")

        # FRAME PASSWORD (para que quede perfecto)
        self.password_frame = ctk.CTkFrame(
            center,            
            width=280,
            height=40,
            fg_color="#ffffff"
        )
        self.password_frame.place(relx=0.5, y=180, anchor="center")

        # ENTRY PASSWORD
        self.entry_password = ctk.CTkEntry(
            self.password_frame,
            placeholder_text="Contraseña",
            show="*",
            fg_color="#FFFFFF",
            width=280,
            height=40,
            corner_radius=8
        )
        self.entry_password.place(x=0, y=0)

        # BOTÓN OJO (alineado perfecto dentro del entry)
        self.btn_eye = ctk.CTkButton(
            self.password_frame,
            text="👁",
            width=25,
            height=25,
            fg_color="transparent",
            hover_color="#FFFFFF",
            text_color="gray",
            command=self.toggle_password
        )
        self.btn_eye.place(x=245, y=7)  # alineado exacto dentro del entry

        # BOTÓN INGRESAR
        self.btn_login = ctk.CTkButton(
            center,
            text="Ingresar",
            width=280,
            height=45,
            corner_radius=10,
            fg_color="#F87C63",
            hover_color="#F4320B",
            command=self.login
        )
        self.btn_login.place(relx=0.5, y=250, anchor="center")

        # BOTÓN REGISTRARSE
        self.btn_register = ctk.CTkButton(
            center,
            text="Registrarse",
            width=280,
            height=45,
            corner_radius=10,
            fg_color="#F87C63",
            hover_color="#F4320B",
            command=self.registrarse
        )
        self.btn_register.place(relx=0.5, y=310, anchor="center")

    def toggle_password(self):
        if self.entry_password.cget("show") == "":
            self.entry_password.configure(show="*")
            self.btn_eye.configure(text="👁")
        else:
            self.entry_password.configure(show="")
            self.btn_eye.configure(text="🙈")

    def registrarse(self):
        self.pack_forget()
        self.callback_registro()        


    def login(self):

        result = AuthService().login(
            self.entry_usuario.get(),
            self.entry_password.get()
        )

        token = result.get("access_token")
        usuario = result.get("usuario")

        if not token or not usuario:
            messagebox.showerror(
                "Error de login",
                result.get("message", "Login inválido")
            )
            return

        self.pack_forget()
        self.callback_login_ok(token, usuario)
