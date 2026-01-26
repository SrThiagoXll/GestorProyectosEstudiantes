import customtkinter as ctk
from tkinter import messagebox

from pantallas.json.usuario_json import validar_login



class LoginView(ctk.CTkFrame):

    def __init__(self, parent, callback_login_ok,callback_registro):
        super().__init__(parent)
        self.parent = parent
        self.callback_login_ok = callback_login_ok
        self.callback_registro = callback_registro

        self.pack(fill="both", expand=True)

        center = ctk.CTkFrame(self, fg_color="transparent")
        center.pack(expand=True)

        ctk.CTkLabel(
            center,
            text="🔐 Iniciar Sesión",
            font=ctk.CTkFont(size=24, weight="bold")
        ).pack(pady=20)

        self.entry_usuario = ctk.CTkEntry(
            center,
            placeholder_text="Usuario",
            width=280,
            height=38
        )
        self.entry_usuario.pack(pady=10)

        self.entry_password = ctk.CTkEntry(
            center,
            placeholder_text="Contraseña",
            show="*",
            width=280,
            height=38
        )
        self.entry_password.pack(pady=10)

        ctk.CTkButton(
            center,
            text="Ingresar",
            width=280,
            height=40,
            fg_color="#F87C63",
            hover_color="#F4320B",
            command=self.login
        ).pack(pady=20)

        ctk.CTkButton(
            center,
            text="Registrarse",
            width=280,
            height=40,
            fg_color="#F87C63",
            hover_color="#F4320B",
            command=self.registrarse
        ).pack(pady=(10, 0))

    def registrarse(self):
        self.pack_forget()
        self.callback_registro()

    def login(self):
        usuario = self.entry_usuario.get().strip()
        password = self.entry_password.get().strip()

        if not usuario or not password:
            messagebox.showerror(
                "Error",
                "Debes ingresar usuario y contraseña"
            )
            return

        user = validar_login(usuario, password)

        if not user:
            messagebox.showerror(
                "Acceso denegado",
                "Usuario o contraseña incorrectos"
            )
            return

        # ✅ LOGIN OK
        self.pack_forget()
        self.callback_login_ok(user)
