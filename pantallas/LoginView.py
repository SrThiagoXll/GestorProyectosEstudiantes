import json
import os

import customtkinter as ctk
from tkinter import messagebox

from pantallas.api.auth_service import AuthService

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
            corner_radius=0,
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
            corner_radius=0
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

        # Checkbox recordar
        self.recordar_var = ctk.BooleanVar()
        self.chk_recordar = ctk.CTkCheckBox(
            center,
            text="Recordarme",
            variable=self.recordar_var,
            hover_color="#0B8BF4",
            fg_color="#0B8BF4",
            text_color="gray",
            checkbox_height=18,
            checkbox_width=18
        )
        self.chk_recordar.place(relx=0.1, rely=0.48)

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

        username = self.entry_usuario.get().strip()
        password = self.entry_password.get().strip()

        if not username or not password:
            messagebox.showwarning(
                "Campos requeridos",
                "Debes ingresar usuario y contraseña"
            )
            return

        result = AuthService().login(username, password)

        if not result["success"]:
            messagebox.showerror(
                "Error de login",
                result.get("message", "Login inválido")
            )
            return

        token = result["access_token"]
        usuario = result["usuario"]

        # Guardar token si está activado "Recordarme"
        if hasattr(self, "recordar_var") and self.recordar_var.get():

            ruta = os.path.join(os.getenv("APPDATA"), "MiApp")
            os.makedirs(ruta, exist_ok=True)

            archivo = os.path.join(ruta, "session.json")

            with open(archivo, "w") as f:
                json.dump({"token": token}, f)

        # Ocultar login
        self.pack_forget()

        # Enviar datos al sistema principal
        self.callback_login_ok(token, usuario)
