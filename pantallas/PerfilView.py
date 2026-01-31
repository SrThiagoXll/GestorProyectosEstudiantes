import customtkinter as ctk

import customtkinter as ctk

class PerfilView(ctk.CTkFrame):

    def __init__(self, parent, usuario, **kwargs):
        super().__init__(parent, **kwargs)

        self.pack(fill="both", expand=True)

        self.usuario = usuario
        self.configure(fg_color="transparent")

        self.build_ui()

    def build_ui(self):
        # 🏷️ Título
        titulo = ctk.CTkLabel(
            self,
            text=f"👤 Perfil de {self.usuario.get('Nombre_Completo')}",
            font=ctk.CTkFont(size=22, weight="bold")
        )
        titulo.pack(pady=(20, 30))

        # 📦 Card
        card = ctk.CTkFrame(self, corner_radius=15)
        card.pack(padx=40, pady=10, fill="x")

        self._campo(card, "Usuario", self.usuario.get("Nombre_Usuario"))
        self._campo(card, "Nombre", self.usuario.get("Nombre_Completo"))
        self._campo(card, "Correo", self.usuario.get("Correo", "No registrado"))

    def _campo(self, parent, label, value):
        frame = ctk.CTkFrame(parent, fg_color="transparent")
        frame.pack(fill="x", padx=20, pady=10)

        lbl = ctk.CTkLabel(
            frame,
            text=f"{label}:",
            width=140,
            anchor="w"
        )
        lbl.pack(side="left")

        entry = ctk.CTkEntry(frame)
        entry.insert(0, str(value))
        entry.configure(state="disabled")
        entry.pack(side="left", fill="x", expand=True)
