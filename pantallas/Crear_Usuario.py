import customtkinter as ctk
from tkinter import messagebox

from pantallas.json.usuario_json import guardar_usuarios


class CrearUsuarioView(ctk.CTkFrame):

    def __init__(self, parent, usuarios, callback_volver, usuario=None):
        super().__init__(parent)

        self.parent = parent
        self.usuarios = usuarios
        self.callback_volver = callback_volver
        self.usuario = usuario

        self.pack(fill="both", expand=True)

        # ================= CONTENEDOR CENTRAL =================
        center = ctk.CTkFrame(self, fg_color="transparent")
        center.pack(expand=True)

        # ================= TÍTULO =================
        ctk.CTkLabel(
            center,
            text="👤 Crear Usuario" if not usuario else "✏️ Editar Usuario",
            font=ctk.CTkFont(size=24, weight="bold")
        ).pack(pady=(10, 20))

        # ================= FRAME FORM =================
        form = ctk.CTkFrame(center, width=650, height=360)
        form.pack()
        form.pack_propagate(False)

        # ================= NOMBRE USUARIO =================
        self.entry_nombre_usuario = ctk.CTkEntry(
            form,
            placeholder_text="Nombre de usuario",
            height=38
        )
        self.entry_nombre_usuario.pack(fill="x", padx=20, pady=(25, 12))

        # ================= NOMBRE COMPLETO =================
        self.entry_nombre_completo = ctk.CTkEntry(
            form,
            placeholder_text="Nombre completo",
            height=38
        )
        self.entry_nombre_completo.pack(fill="x", padx=20, pady=(0, 12))

        # ================= CORREO =================
        self.entry_correo = ctk.CTkEntry(
            form,
            placeholder_text="Correo electrónico",
            height=38
        )
        self.entry_correo.pack(fill="x", padx=20, pady=(0, 12))

        # ================= CONTRASEÑA =================
        self.entry_contraseña = ctk.CTkEntry(
            form,
            placeholder_text="Contraseña",
            show="*",
            height=38
        )
        self.entry_contraseña.pack(fill="x", padx=20, pady=(0, 12))

        # ================= ROL =================
        self.combo_rol = ctk.CTkComboBox(
            form,
            values=["Administrador", "Usuario", "Invitado"],
            height=36
        )
        self.combo_rol.set("Usuario")
        self.combo_rol.pack(fill="x", padx=20, pady=(0, 18))

        # ================= BOTONES =================
        botones = ctk.CTkFrame(center, fg_color="transparent")
        botones.pack(pady=25)

        ctk.CTkButton(
            botones,
            text="Cancelar",
            width=160,
            fg_color="#7a7a7a",
            hover_color="#F4320B",
            command=self.cancelar
        ).pack(side="left", padx=12)

        ctk.CTkButton(
            botones,
            text="Guardar",
            width=160,
            command=self.guardar,
            fg_color="#F87C63",
            hover_color="#F4320B"
        ).pack(side="left", padx=12)

        if self.usuario:
            self.cargar_datos()

    # ================= LÓGICA =================

    def cargar_datos(self):
        self.entry_nombre_usuario.insert(0, self.usuario["Nombre_Usuario"])
        self.entry_nombre_completo.insert(0, self.usuario["Nombre_Completo"])
        self.entry_correo.insert(0, self.usuario["Correo"])
        self.entry_contraseña.insert(0, self.usuario["Contraseña"])
        self.combo_rol.set(self.usuario["Rol"])

        # No permitir cambiar username en edición
        self.entry_nombre_usuario.configure(state="disabled")

    def guardar(self):
        nombre_usuario = self.entry_nombre_usuario.get().strip()
        nombre_completo = self.entry_nombre_completo.get().strip()
        correo = self.entry_correo.get().strip()
        contraseña = self.entry_contraseña.get().strip()
        rol = self.combo_rol.get()

        # ================= VALIDACIONES =================
        if not all([nombre_usuario, nombre_completo, correo, contraseña, rol]):
            messagebox.showerror("Error", "Todos los campos son obligatorios")
            return

        if len(nombre_usuario) > 18:
            messagebox.showerror("Error", "El nombre de usuario no puede superar 18 caracteres")
            return

        if not self.usuario:
            # Validar únicos
            for u in self.usuarios:
                if u["Nombre_Usuario"] == nombre_usuario:
                    messagebox.showerror("Error", "El nombre de usuario ya existe")
                    return
                if u["Correo"] == correo:
                    messagebox.showerror("Error", "El correo ya existe")
                    return

        if self.usuario:  # ✏️ EDICIÓN
            self.usuario["Nombre_Completo"] = nombre_completo
            self.usuario["Correo"] = correo
            self.usuario["Contraseña"] = contraseña
            self.usuario["Rol"] = rol
        else:  # ➕ NUEVO
            self.usuarios.append({
                "Nombre_Usuario": nombre_usuario,
                "Nombre_Completo": nombre_completo,
                "Correo": correo,
                "Contraseña": contraseña,
                "Rol": rol
            })

        guardar_usuarios(self.usuarios)
        self.pack_forget()
        self.callback_volver()

    def cancelar(self):
        self.pack_forget()
        self.callback_volver()
