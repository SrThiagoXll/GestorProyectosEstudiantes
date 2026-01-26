import customtkinter as ctk

from pantallas.Crear_Tarea import CrearTareaView

#from pantallas.Crear_Tarea import CrearTareaView

class Tareas_View(ctk.CTkFrame):

    def __init__(self, parent, proyecto,proyectos, callback_volver, callback_crear_tarea,tarea=None):
        super().__init__(parent)
        self.parent = parent
        self.proyecto = proyecto
        self.proyectos = proyectos
        self.tarea = tarea
        self.callback_volver = callback_volver
        self.callback_crear_tarea = callback_crear_tarea

        self.pack(fill="both", expand=True)
        self.render()

    def render(self):
        self.clear()

        # ================= HEADER =================
        header = ctk.CTkFrame(self)
        header.pack(fill="x", padx=20, pady=10)

        ctk.CTkLabel(
            header,
            text=f"✅ Tareas - {self.proyecto['Nombre_Proyecto']}",
            font=ctk.CTkFont(size=20, weight="bold")
        ).pack(side="left")

        ctk.CTkButton(
            header,
            text="⬅ Volver a proyectos",
            command=self.callback_volver,
            fg_color="#F87C63",
            hover_color="#F4320B"
        ).pack(side="right")

        # ================= CONTENIDO =================
        body = ctk.CTkFrame(self, fg_color="transparent")
        body.pack(fill="both", expand=True, padx=20, pady=10)

        if not self.proyecto["tareas"]:
            self.mostrar_sin_tareas(body)
        else:
            self.mostrar_tareas(body)

    def mostrar_sin_tareas(self, parent):
        ctk.CTkLabel(
            parent,
            text="Este proyecto no tiene tareas aún",
            font=ctk.CTkFont(size=14)
        ).pack(pady=20)

        ctk.CTkButton(
            parent,
            text="➕ Crear tarea",
            width=200,
            command=lambda: self.callback_crear_tarea(self.proyecto),
            fg_color="#F87C63",
            hover_color="#F4320B"
        ).pack()

    def mostrar_tareas(self, parent):
        for tarea in self.proyecto["tareas"]:
            card = ctk.CTkFrame(parent)
            card.pack(fill="x", pady=8)

            ctk.CTkLabel(
                card,
                text=tarea["Nombre_Tarea"],
                font=ctk.CTkFont(size=15, weight="bold")
            ).pack(anchor="w", padx=15, pady=(10, 0))

            ctk.CTkLabel(
                card,
                text=f'Descripción: {tarea["Descripción"]}',
                wraplength=700,
                justify="left",
                font=ctk.CTkFont(family="Arial")
            ).pack(anchor="w", padx=15, pady=(0, 10))

            ctk.CTkLabel(
                card,
                text=f'Prioridad: {tarea["Prioridad"]}',
                wraplength=700,
                justify="left",
                font=ctk.CTkFont(family="Arial")
            ).pack(anchor="w", padx=15, pady=(0, 15))

            ctk.CTkButton(
                card,
                text="✏️ Editar",
                width=40,
                command=lambda t=tarea: self.editar_tarea(t)
            ).pack(side="right", padx=5)

        # -------- Botón agregar más --------
        ctk.CTkButton(
            parent,
            text="➕ Agregar otra tarea",
            width=220,
            command=lambda: self.callback_crear_tarea(self.proyecto),
            fg_color="#F87C63",
            hover_color="#F4320B"
        ).pack(pady=20)

    def editar_tarea(self, tarea):
        self.pack_forget()
        CrearTareaView(
            parent=self.parent,
            proyectos=self.proyectos,
            proyecto=self.proyecto,   # 🔥 proyecto actual
            tarea=tarea,              # 🔥 tarea a editar
            callback_volver=self.callback_volver
        )

    def clear(self):
        for widget in self.winfo_children():
            widget.destroy()