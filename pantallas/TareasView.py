import customtkinter as ctk
from tkinter import messagebox
from pantallas.AsignarTareaView import AsignarTareaView
from pantallas.api.tarea_api import eliminar_tarea, obtener_tareas
from pantallas.Crear_Tarea import CrearTareaView


class Tareas_View(ctk.CTkFrame):

    def __init__(self, parent, proyecto, proyectos, usuarios,
                 callback_volver, callback_crear_tarea,
                 callback_asignar_tarea=None, tarea=None):

        super().__init__(parent)

        self.parent = parent
        self.proyecto = proyecto
        self.proyectos = proyectos
        self.usuarios = usuarios
        self.callback_volver = callback_volver
        self.callback_crear_tarea = callback_crear_tarea
        self.callback_asignar_tarea = callback_asignar_tarea
        self.tarea = tarea

        self.tareas = obtener_tareas(self.proyecto["Proyecto_ID"])
        self.cards = {}

        self.place(relwidth=1, relheight=1)

        self.render()

    # ================= RENDER PRINCIPAL =================
    def render(self):
        self.clear()

        # HEADER
        self.header = ctk.CTkFrame(self, fg_color="transparent")
        self.header.place(relx=0, rely=0, relwidth=1, relheight=0.12)

        titulo = ctk.CTkLabel(
            self.header,
            text=f"✅ {self.proyecto['Nombre_Proyecto']}",
            font=ctk.CTkFont(size=20, weight="bold")
        )
        titulo.place(relx=0.02, rely=0.3)

        btn_volver = ctk.CTkButton(
            self.header,
            text="⬅ Volver a proyectos",
            command=self.callback_volver,
            hover_color="#F87C63",
            fg_color="#F4320B"
        )
        btn_volver.place(relx=0.78, rely=0.25, relwidth=0.18)

        # BODY
        self.body = ctk.CTkFrame(self, fg_color="transparent")
        self.body.place(relx=0, rely=0.13, relwidth=1, relheight=0.87)

        if not self.tareas:
            self.mostrar_sin_tareas()
        else:
            self.mostrar_tareas()

    # ================= SIN TAREAS =================
    def mostrar_sin_tareas(self):

        label = ctk.CTkLabel(
            self.body,
            text="Este proyecto no tiene tareas aún",
            font=ctk.CTkFont(size=14)
        )
        label.place(relx=0.5, rely=0.3, anchor="center")

        btn = ctk.CTkButton(
            self.body,
            text="➕ Crear tarea",
            command=lambda: self.callback_crear_tarea(self.proyecto),
            fg_color="#F87C63",
            hover_color="#F4320B"
        )
        btn.place(relx=0.5, rely=0.4, relwidth=0.25, anchor="center")

    # ================= LISTADO =================
    def mostrar_tareas(self):

        for widget in self.body.winfo_children():
            widget.destroy()

        columnas = 2
        ancho_card = 0.46      # 🔥 más ancho
        altura_card = 0.30     # altura equilibrada
        espacio_x = 0.04
        espacio_y = 0.05

        margen_inicial_x = (1 - (columnas * ancho_card + (columnas - 1) * espacio_x)) / 2

        for i, tarea in enumerate(self.tareas):

            fila = i // columnas
            columna = i % columnas

            relx_position = margen_inicial_x + columna * (ancho_card + espacio_x)
            rely_position = 0.03 + fila * (altura_card + espacio_y)

            card = ctk.CTkFrame(
                self.body,
                fg_color="#ffffff",
                corner_radius=15
            )
            card.place(
                relx=relx_position,
                rely=rely_position,
                relwidth=ancho_card,
                relheight=altura_card
            )

            self.cards[tarea["Tarea_ID"]] = card

            # HEADER
            header = ctk.CTkFrame(card, fg_color="#f5f5f5")
            header.place(relx=0, rely=0, relwidth=1, relheight=0.25)

            ctk.CTkLabel(
                header,
                text=tarea["Nombre_Tarea"],
                font=ctk.CTkFont(size=14, weight="bold")
            ).place(relx=0.04, rely=0.3)

            # DESCRIPCIÓN
            ctk.CTkLabel(
                card,
                text=tarea["Descripción"],
                wraplength=500,
                justify="left"
            ).place(relx=0.04, rely=0.32)

            # ctk.CTkLabel(
            #     card,
            #     text=f'Prioridad: {tarea["Prioridad"]}'
            # ).place(relx=0.04, rely=0.65)

            # ctk.CTkLabel(
            #     card,
            #     text=f'Estado: {tarea["Estado_Tarea"]}',
            #     font=ctk.CTkFont(size=11, slant="italic"),
            #     text_color="gray"
            # ).place(relx=0.04, rely=0.75)

            # BOTONES (alineados a la derecha correctamente)
            ctk.CTkButton(
                card,
                text="📌",
                width=35,
                fg_color="#4CAF50",
                hover_color="#3e8e41",
                command=lambda t=tarea: self.callback_asignar_tarea(self.proyecto, t)
            ).place(relx=0.70, rely=0.78)

            ctk.CTkButton(
                card,
                text="✏️",
                width=35,
                fg_color="#FAA18F",
                hover_color="#F87C63",
                command=lambda t=tarea: self.editar_tarea(t)
            ).place(relx=0.80, rely=0.78)

            ctk.CTkButton(
                card,
                text="🗑️",
                width=35,
                fg_color="#b02a2a",
                hover_color="#8f1f1f",
                command=lambda t=tarea: self.eliminar_tarea(t)
            ).place(relx=0.90, rely=0.78)

        # BOTÓN FINAL
        total_filas = (len(self.tareas) + columnas - 1) // columnas

        btn_final = ctk.CTkButton(
            self.body,
            text="➕ Agregar otra tarea",
            command=lambda: self.callback_crear_tarea(self.proyecto),
            fg_color="#F87C63",
            hover_color="#F4320B"
        )
        btn_final.place(
            relx=0.5,
            rely=0.05 + total_filas * (altura_card + espacio_y),
            relwidth=0.35,
            anchor="n"
        )

    # ================= REFRESH =================
    def refrescar_tareas(self):
        self.tareas = obtener_tareas(self.proyecto["Proyecto_ID"])
        self.mostrar_tareas()

    # ================= EDITAR =================
    def editar_tarea(self, tarea):
        self.place_forget()
        CrearTareaView(
            parent=self.parent,
            proyectos=self.proyectos,
            proyecto=self.proyecto,
            tarea=tarea,
            callback_volver=self.callback_volver
        )

    # ================= ELIMINAR =================
    def eliminar_tarea(self, tarea):
        tarea_id = tarea["Tarea_ID"]

        confirmar = messagebox.askyesno(
            "Eliminar tarea",
            f"¿Seguro que deseas eliminar la tarea:\n\n{tarea['Nombre_Tarea']}?"
        )

        if not confirmar:
            return

        try:
            eliminar_tarea(tarea_id)

            self.tareas = [
                t for t in self.tareas
                if t["Tarea_ID"] != tarea_id
            ]

            self.render()

            messagebox.showinfo("Éxito", "Tarea eliminada correctamente")

        except Exception as e:
            messagebox.showerror("Error", str(e))

    # ================= LIMPIAR =================
    def clear(self):
        for widget in self.winfo_children():
            widget.destroy()