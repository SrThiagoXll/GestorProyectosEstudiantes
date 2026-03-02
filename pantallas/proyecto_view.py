from tkinter import messagebox
import customtkinter as ctk
from pantallas.Crear_Proyecto import CrearProyectoView
from pantallas.TareasView import Tareas_View
from pantallas.api.proyectos_api import eliminar_proyecto
from pantallas.json.utilidades_json import calcular_resumen_proyecto


class ProyectosView(ctk.CTkFrame):

    def __init__(self, parent, proyectos, show_tareas_callback):
        super().__init__(parent)

        self.parent = parent
        self.proyectos = proyectos
        self.show_tareas_callback = show_tareas_callback
        self.cards = {}

        # ocupar todo el espacio del content
        self.place(relwidth=1, relheight=1)

        # ================= TÍTULO =================
        self.titulo = ctk.CTkLabel(
            self,
            text="📁 Proyectos",
            font=ctk.CTkFont(size=22, weight="bold")
        )
        self.titulo.place(x=20, y=20)

        # ================= BOTÓN CREAR =================
        self.btn_crear = ctk.CTkButton(
            self,
            text="➕ Crear Proyecto",
            command=self.Abrir_crear_proyecto,
            fg_color="#F87C63",
            hover_color="#F4320B"
        )
        self.btn_crear.place(relx=1, x=-200, y=20)

        # ================= CONTENEDOR =================
        self.container = ctk.CTkFrame(self)
        self.container.place(x=20, y=80, relwidth=0.96, relheight=0.85)

        self.render_proyectos()

    # ================= COLORES =================
    def color_progreso(self, porcentaje):
        if porcentaje == 0:
            return "#9e9e9e"
        elif porcentaje < 100:
            return "#f9a825"
        return "#2e7d32"

    # ================= RENDER =================
    def render_proyectos(self):

        for widget in self.container.winfo_children():
            widget.destroy()

        if not self.proyectos:
            ctk.CTkLabel(
                self.container,
                text="No hay proyectos creados",
                text_color="gray"
            ).place(relx=0.5, rely=0.5, anchor="center")
            return

        columnas = 3
        card_width = 300
        card_height = 260
        espacio_x = 20
        espacio_y = 20

        col = 0
        row = 0

        for proyecto in self.proyectos:

            resumen = calcular_resumen_proyecto(proyecto)
            porcentaje = resumen["porcentaje"]

            if porcentaje == 0:
                color_barra = "#bdbdbd"
                color_texto = "#616161"
            elif porcentaje < 100:
                color_barra = "#f9a825"
                color_texto = "#f57f17"
            else:
                color_barra = "#2e7d32"
                color_texto = "#1b5e20"

            x = col * (card_width + espacio_x)
            y = row * (card_height + espacio_y)

            card = ctk.CTkFrame(
                self.container,
                width=card_width,
                height=card_height,
                corner_radius=15,
                fg_color="#f7f7f7",
                cursor="hand2"
            )
            card.place(x=x, y=y)

            card.bind("<Button-1>", lambda e, p=proyecto: self.show_tareas_callback(p))

            # ================= CONTENIDO =================

            nombre = ctk.CTkLabel(
                card,
                text=proyecto["Nombre_Proyecto"],
                font=ctk.CTkFont(size=15, weight="bold")
            )
            nombre.place(x=15, y=12)

            descripcion = ctk.CTkLabel(
                card,
                text=proyecto["Descripción"],
                font=ctk.CTkFont(size=12),
                wraplength=260,
                justify="left"
            )
            descripcion.place(x=15, y=40)

            fechas = ctk.CTkLabel(
                card,
                text=f"{proyecto['Fecha_Inicio']} → {proyecto['Fecha_Final']}",
                text_color="gray",
                font=ctk.CTkFont(size=11)
            )
            fechas.place(x=15, y=110)

            stats = ctk.CTkLabel(
                card,
                text=(
                    f"📌 {resumen['total']}  "
                    f"⏳ {resumen['pendientes']}  "
                    f"🔄 {resumen['progreso']}  "
                    f"✅ {resumen['finalizadas']}"
                ),
                text_color="gray",
                font=ctk.CTkFont(size=11)
            )
            stats.place(x=15, y=135)

            progreso_label = ctk.CTkLabel(
                card,
                text=f"Progreso: {porcentaje}%",
                text_color=color_texto,
                font=ctk.CTkFont(size=11)
            )
            progreso_label.place(x=15, y=160)

            progress = ctk.CTkProgressBar(
                card,
                width=260,
                height=10,
                progress_color=color_barra,
                fg_color="#e0e0e0"
            )
            progress.place(x=15, y=185)

            valor = max(porcentaje / 100, 0.03 if porcentaje > 0 else 0)
            progress.set(valor)

            # ================= BOTONES =================
            btn_editar = ctk.CTkButton(
                card,
                text="✏️",
                width=40,
                fg_color="#FAA18F",
                hover_color="#F87C63",
                command=lambda p=proyecto: self.editar_proyecto(p)
            )
            btn_editar.place(x=15, y=210)

            btn_eliminar = ctk.CTkButton(
                card,
                text="🗑️",
                width=40,
                fg_color="#b02a2a",
                hover_color="#8f1f1f",
                command=lambda p=proyecto: self.eliminar_proyecto(p)
            )
            btn_eliminar.place(x=card_width - 55, y=210)

            proyecto_id = proyecto["Proyecto_ID"]

            self.cards[proyecto_id] = {
                "card": card,
                "nombre": nombre,
                "descripcion": descripcion,
                "fechas": fechas,
                "progress": progress
            }

            col += 1
            if col >= columnas:
                col = 0
                row += 1

    # ================= RESTO DE MÉTODOS =================

    def actualizar_card(self, proyecto):
        self.render_proyectos()

    def Abrir_crear_proyecto(self):
        self.place_forget()
        CrearProyectoView(self.parent, self.proyectos, self.mostrar)

    def mostrar(self, proyecto=None):
        self.place(relwidth=1, relheight=1)
        self.render_proyectos()

    def abrir_proyecto(self, proyecto):
        self.place_forget()
        Tareas_View(
            self.parent,
            proyecto=proyecto,
            volver_callback=self.mostrar
        )

    def editar_proyecto(self, proyecto):
        self.place_forget()
        CrearProyectoView(
            self.parent,
            self.proyectos,
            callback_volver=self.mostrar,
            proyecto=proyecto
        )

    def eliminar_proyecto(self, proyecto):
        proyecto_id = proyecto["Proyecto_ID"]

        confirmar = messagebox.askyesno(
            "Eliminar proyecto",
            f"¿Seguro que deseas eliminar el proyecto:\n\n{proyecto['Nombre_Proyecto']}?"
        )

        if not confirmar:
            return

        try:
            eliminar_proyecto(proyecto_id)

            self.proyectos = [
                p for p in self.proyectos
                if p["Proyecto_ID"] != proyecto_id
            ]

            self.render_proyectos()

            messagebox.showinfo("Éxito", "Proyecto eliminado correctamente")

        except Exception as e:
            messagebox.showerror("Error", str(e))