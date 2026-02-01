import customtkinter as ctk
from tkinter import messagebox
from pantallas.AsignarTareaView import AsignarTareaView
from pantallas.api.tarea_api import obtener_tareas
from pantallas.json.utilidades_json import guardar_proyectos
from pantallas.Crear_Tarea import CrearTareaView


class Tareas_View(ctk.CTkFrame):

    def __init__(self, parent, proyecto, proyectos, usuarios, callback_volver, callback_crear_tarea, callback_asignar_tarea=None, tarea=None):
        super().__init__(parent)

        self.parent = parent
        self.proyecto = proyecto
        self.proyectos = proyectos
        self.usuarios = usuarios        
        self.callback_volver = callback_volver
        self.callback_crear_tarea = callback_crear_tarea
        self.callback_asignar_tarea = callback_asignar_tarea
        self.tarea = tarea        

        # 🔹 Cargar tareas UNA sola vez
        self.tareas = obtener_tareas(self.proyecto["Proyecto_ID"])
        

        self.pack(fill="both", expand=True)
        self.render()

    # ================= RENDER PRINCIPAL =================
    def render(self):
        self.clear()

        # ---------- HEADER ----------
        header = ctk.CTkFrame(self)
        header.pack(fill="x", padx=20, pady=10)

        ctk.CTkLabel(
            header,
            text=f"✅ {self.proyecto['Nombre_Proyecto']}",
            font=ctk.CTkFont(size=20, weight="bold")
        ).pack(side="left")

        ctk.CTkButton(
            header,
            text="⬅ Volver a proyectos",
            command=self.callback_volver,
            hover_color="#F87C63",
            fg_color="#F4320B"
        ).pack(side="right")

        # ---------- BODY ----------
        self.body = ctk.CTkFrame(self, fg_color="transparent")
        self.body.pack(fill="both", expand=True, padx=20, pady=10)

        if not self.tareas:
            self.mostrar_sin_tareas(self.body)
        else:
            self.mostrar_tareas(self.body)

    # ================= SIN TAREAS =================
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

    def volver_a_tareas(self):
        self.refrescar_tareas()

    # ================= LISTADO =================
    def mostrar_tareas(self, parent):
        
        for widget in parent.winfo_children():
            widget.destroy()

        if not self.tareas:
            self.mostrar_sin_tareas(parent)
            return

        for tarea in self.tareas:
            card = ctk.CTkFrame(
                self.body,
                corner_radius=0,
                fg_color="#ffffff",
                border_width=1,
                border_color="#dcdcdc"
            )
            card.pack(fill="x", padx=20, pady=10)

            # =====================
            # HEADER
            # =====================
            header = ctk.CTkFrame(card, corner_radius=0, fg_color="#f5f5f5")
            header.pack(fill="x")

            ctk.CTkLabel(
                header,
                text=tarea["Nombre_Tarea"],
                font=ctk.CTkFont(size=15, weight="bold")
            ).pack(anchor="w", padx=15, pady=10)

            # =====================
            # CUERPO
            # =====================
            body = ctk.CTkFrame(card, corner_radius=0, fg_color="transparent")
            body.pack(fill="x", pady=5)

            ctk.CTkLabel(
                body,
                text=f'Descripción: {tarea["Descripción"]}',
                wraplength=700,
                justify="left"
            ).pack(anchor="w", padx=15, pady=(5, 10))

            ctk.CTkLabel(
                body,
                text=f'Prioridad: {tarea["Prioridad"]}'
            ).pack(anchor="w", padx=15)

            estado_finalizada = tarea["Estado_Tarea"] == "Finalizada"

            ctk.CTkLabel(
                body,
                text=f'Estado: {tarea["Estado_Tarea"]}',
                font=ctk.CTkFont(size=12, slant="italic"),
                text_color="gray"
            ).pack(anchor="w", padx=15, pady=(0, 10))

            # =====================
            # ACCIONES
            # =====================
            acciones = ctk.CTkFrame(card, corner_radius=0, fg_color="transparent")
            acciones.pack(fill="x", padx=10, pady=(0, 10))

            ctk.CTkButton(
                acciones,
                text="🗑️ Eliminar",
                command=lambda t=tarea: self.eliminar_tarea(t),
                fg_color="#b02a2a",
                hover_color="#8f1f1f",
                state="disabled" if estado_finalizada else "normal",
                width=110
            ).pack(side="right", padx=5)

            ctk.CTkButton(
                acciones,
                text="✏️ Editar",
                command=lambda t=tarea: self.editar_tarea(t),
                fg_color="#FAA18F",
                hover_color="#F87C63",
                width=100
            ).pack(side="right", padx=5)

            ctk.CTkButton(
                acciones,
                text="📌 Asignar",
                command=lambda t=tarea: self.callback_asignar_tarea(self.proyecto, t),
                width=100
            ).pack(side="right", padx=5)

        # ---------- BOTÓN FINAL ----------
        ctk.CTkButton(
            parent,
            text="➕ Agregar otra tarea",
            width=220,
            command=lambda: self.callback_crear_tarea(self.proyecto),
            fg_color="#F87C63",
            hover_color="#F4320B"
        ).pack(pady=25)


    def refrescar_tareas(self):
        self.tareas = obtener_tareas(self.proyecto["Proyecto_ID"])
        self.mostrar_tareas(self.body)


    def editar_tarea(self, tarea):
        self.pack_forget()
        CrearTareaView(
            parent=self.parent,
            proyectos=self.proyectos,
            proyecto=self.proyecto,   # 🔥 proyecto actual
            tarea=tarea,              # 🔥 tarea a editar
            callback_volver=self.callback_volver
        )

    def eliminar_tarea(self, tarea):
        confirmar = messagebox.askyesno(
            "Eliminar tarea",
            f"¿Seguro que deseas eliminar la tarea:\n\n{tarea['Nombre_Tarea']}?"
        )

        if not confirmar:
            return

        # Eliminar la tarea del proyecto actual
        self.proyecto["tareas"].remove(tarea)

        # Guardar cambios en JSON
        guardar_proyectos(self.proyectos)

        # Volver a renderizar la vista
        self.render()

    def asignar_tarea(self, tarea):
        self.clear_content()
        AsignarTareaView(
            parent=self.parent,
            usuarios=self.usuarios,
            tarea=tarea,
            callback_volver=lambda: self.show_tareas(self.proyecto)
        ).pack(fill="both", expand=True)    

    def clear(self):
        for widget in self.winfo_children():
            widget.destroy()