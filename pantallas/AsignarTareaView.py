import customtkinter as ctk
from tkinter import messagebox
from tkcalendar import DateEntry
from pantallas.api.tarea_api import asignar_tarea

class AsignarTareaView(ctk.CTkFrame):
    def __init__(self, parent, usuarios, tarea, callback_volver):
        super().__init__(parent)
        self.usuarios = usuarios
        self.tarea = tarea
        self.callback_volver = callback_volver

        self.pack(fill="both", expand=True, padx=20, pady=20) 

        self.usuarios_dict = {
            u["Nombre_Usuario"]: u["Usuario_ID"]
            for u in self.usuarios
        }                      

        self.configure(fg_color="transparent")
        self.build_ui()

    def build_ui(self):
        # Título
        titulo = ctk.CTkLabel(
            self,
            text="📌 Asignar Tarea",
            font=ctk.CTkFont(size=22, weight="bold")
        )
        titulo.pack(pady=(20, 10))

        subtitulo = ctk.CTkLabel(
            self,
            text=f"Tarea: {self.tarea['Nombre_Tarea']}",
            font=ctk.CTkFont(size=14)
        )
        subtitulo.pack(pady=(0, 20))

        # Card principal
        card = ctk.CTkFrame(self, corner_radius=15, fg_color="#F5F5F5")
        card.pack(padx=40, pady=10, fill="x")
        
        # Usuario
        ctk.CTkLabel(card, text="Usuario").pack(anchor="w", padx=20, pady=(20, 5))
        self.cmb_usuario = ctk.CTkComboBox(
            card,
            values=list(self.usuarios_dict.keys()),
            state="readonly"
        )
        self.cmb_usuario.pack(fill="x", padx=20)

        if self.usuarios_dict:
            self.cmb_usuario.set(list(self.usuarios_dict.keys())[0])
        
        # Fecha inicio
        ctk.CTkLabel(card, text="Fecha de inicio").pack(anchor="w", padx=20, pady=(15, 5))
        self.fecha_inicio = DateEntry(card,font=("Segoe UI", 14), date_pattern="yyyy-mm-dd")
        self.fecha_inicio.pack(fill="x", padx=20)

        # Fecha vencimiento
        ctk.CTkLabel(card, text="Fecha de vencimiento").pack(anchor="w", padx=20, pady=(15, 5))
        self.fecha_vencimiento = DateEntry(card,font=("Segoe UI", 14), date_pattern="yyyy-mm-dd")
        self.fecha_vencimiento.pack(fill="x", padx=20)        

        # Botones
        botones = ctk.CTkFrame(self, fg_color="transparent")
        botones.pack(pady=30)

        ctk.CTkButton(
            botones,
            text="⬅ Volver",
            fg_color="#888",
            command=self.callback_volver
        ).pack(side="left", padx=10)

        ctk.CTkButton(
            botones,
            text="✅ Asignar",
            fg_color="#4CAF50",
            command=self.asignar
        ).pack(side="left", padx=10)

    def asignar(self):
        nombre_usuario = self.cmb_usuario.get()
        
        fecha_inicio = self.fecha_inicio.get_date().strftime("%Y-%m-%d")
        fecha_vencimiento = self.fecha_vencimiento.get_date().strftime("%Y-%m-%d")     

        # 🔥 Aquí irá el POST al API después
        try:
            asignar_tarea(
                Usuario_ID=self.usuarios_dict[nombre_usuario],
                Fecha_Asignacion=fecha_inicio,
                Fecha_Vencimiento=fecha_vencimiento,
                Tarea_ID=self.tarea["Tarea_ID"]
            )

            messagebox.showinfo("Éxito", "Tarea asignada correctamente")
            self.callback_volver()

        except Exception as e:
            messagebox.showerror("Error", str(e))
