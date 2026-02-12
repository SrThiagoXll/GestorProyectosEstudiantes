from tkinter import messagebox
import customtkinter as ctk
from pantallas.Crear_Proyecto import CrearProyectoView
from pantallas.TareasView import Tareas_View
from pantallas.api.proyectos_api import eliminar_proyecto
from pantallas.json.utilidades_json import calcular_resumen_proyecto, guardar_proyectos


class ProyectosView(ctk.CTkFrame):

    def __init__(self, parent, proyectos, show_tareas_callback):
        super().__init__(parent)
        self.parent = parent
        self.proyectos = proyectos       
        self.show_tareas_callback = show_tareas_callback
        self.cards = {}

        self.pack(fill="both", expand=True, padx=20, pady=20)

        # Título
        ctk.CTkLabel(
            self,
            text="📁 Proyectos",
            font=ctk.CTkFont(size=22, weight="bold")
        ).pack(anchor="w", pady=(0, 10))

        # Botón crear proyecto
        ctk.CTkButton(
            self,
            text="➕ Crear Proyecto",
            command=self.Abrir_crear_proyecto,
            fg_color="#F87C63",
            hover_color="#F4320B"
        ).pack(anchor="e", pady=(0, 10))

        self.container = ctk.CTkFrame(self)
        self.container.pack(fill="both", expand=True)       

        self.render_proyectos()

    def scrollbar(self):
        self.scroll = ctk.CTkScrollableFrame(
        self.container,
        command=self.render_proyectos(),
    )
        self.scroll.grid(row=0, column=1, sticky="ns")


    def color_progreso(self, porcentaje):
        if porcentaje == 0:
            return "#9e9e9e"
        elif porcentaje < 100:
            return "#f9a825"
        return "#2e7d32"

    def render_proyectos(self):
        # Limpiar contenedor
        for widget in self.container.winfo_children():
            widget.destroy()

        if not self.proyectos:
            ctk.CTkLabel(
                self.container,
                text="No hay proyectos creados",
                text_color="gray"
            ).pack(pady=30)
            return

        columnas = 3  # cantidad de cards por fila
        row = 0
        col = 0

        for proyecto in self.proyectos:
            resumen = calcular_resumen_proyecto(proyecto)
            porcentaje = resumen["porcentaje"]

            # ================= COLORES SEGÚN PROGRESO =================
            if porcentaje == 0:
                color_barra = "#bdbdbd"
                color_texto = "#616161"
            elif porcentaje < 100:
                color_barra = "#f9a825"
                color_texto = "#f57f17"
            else:
                color_barra = "#2e7d32"
                color_texto = "#1b5e20"

            # ================= CARD =================
            card = ctk.CTkFrame(
                self.container,
                width=300,
                height=260,
                corner_radius=15,
                fg_color="#f7f7f7",
                cursor="hand2"
            )
            card.grid(row=row, column=col, padx=12, pady=12, sticky="n")
            card.grid_propagate(False)

            # Click en todo el card
            card.bind("<Button-1>", lambda e, p=proyecto: self.show_tareas_callback(p))

            # ================= CONTENIDO =================
            nombre = ctk.CTkLabel(
                card,
                text=proyecto["Nombre_Proyecto"],
                font=ctk.CTkFont(size=15, weight="bold")
            )
            nombre.pack(anchor="w", padx=15, pady=(12, 2))

            descripcion = ctk.CTkLabel(
                card,
                text=proyecto["Descripción"],
                font=ctk.CTkFont(size=12),
                wraplength=260,
                justify="left"
            )
            descripcion.pack(anchor="w", padx=15)

            fechas = ctk.CTkLabel(
                card,
                text=f"{proyecto['Fecha_Inicio']} → {proyecto['Fecha_Final']}",
                text_color="gray",
                font=ctk.CTkFont(size=11)
            )
            fechas.pack(anchor="w", padx=15, pady=(6, 6))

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
            stats.pack(anchor="w", padx=15)

            ctk.CTkLabel(
                card,
                text=f"Progreso: {porcentaje}%",
                text_color=color_texto,
                font=ctk.CTkFont(size=11)
            ).pack(anchor="w", padx=15, pady=(6, 2))

            # ================= BARRA =================
            progress = ctk.CTkProgressBar(
                card,
                height=10,
                progress_color=color_barra,
                fg_color="#e0e0e0"
            )
            valor = max(porcentaje / 100, 0.03 if porcentaje > 0 else 0)
            progress.set(valor)
            progress.pack(fill="x", padx=15, pady=(2, 10))

            # ================= BOTONES =================
            acciones = ctk.CTkFrame(card, fg_color="transparent")
            acciones.pack(fill="x", padx=10, pady=(0, 10))

            ctk.CTkButton(
                acciones,
                text="✏️",
                width=40,
                fg_color="#FAA18F",
                hover_color="#F87C63",
                command=lambda p=proyecto: self.editar_proyecto(p)
            ).pack(side="left", padx=5)

            ctk.CTkButton(
                acciones,
                text="🗑️",
                width=40,
                fg_color="#b02a2a",
                hover_color="#8f1f1f",
                command=lambda p=proyecto: self.eliminar_proyecto(p)
            ).pack(side="right", padx=5)

            # Bind en labels
            for w in (nombre, fechas, descripcion):
                w.bind("<Button-1>", lambda e, p=proyecto: self.show_tareas_callback(p))

            proyecto_id = proyecto["Proyecto_ID"]

            # ================= GRID CONTROL =================
            col += 1
            if col >= columnas:
                col = 0
                row += 1

            self.cards[proyecto_id] = {
                "card": card,
                "nombre": nombre,
                "descripcion": descripcion,
                "fechas": fechas,
                "progress": progress
            }

    def actualizar_card(self, proyecto):
        proyecto_id = proyecto["Proyecto_ID"]
        data = self.cards.get(proyecto_id)

        if not data:
            return  # por seguridad

        resumen = calcular_resumen_proyecto(proyecto)
        porcentaje = resumen["porcentaje"]

        # colores
        if porcentaje == 0:
            color_barra = "#bdbdbd"
            color_texto = "#616161"
        elif porcentaje < 100:
            color_barra = "#f9a825"
            color_texto = "#f57f17"
        else:
            color_barra = "#2e7d32"
            color_texto = "#1b5e20"

        # actualizar textos
        data["nombre"].configure(text=proyecto["Nombre_Proyecto"])
        data["descripcion"].configure(text=proyecto["Descripción"])
        data["fechas"].configure(
            text=f"{proyecto['Fecha_Inicio']} → {proyecto['Fecha_Final']}"
        )

        # progreso
        valor = max(porcentaje / 100, 0.03 if porcentaje > 0 else 0)
        data["progress"].configure(progress_color=color_barra)
        data["progress"].set(valor)

        # ✨ pequeño highlight visual
        card = data["card"]
        card.configure(fg_color="#fff1ee")
        self.after(250, lambda: card.configure(fg_color="#f7f7f7"))



    def Abrir_crear_proyecto(self):
        self.pack_forget()
        CrearProyectoView(self.parent, self.proyectos, self.mostrar)

    def mostrar(self, proyecto=None):
        self.pack(fill="both", expand=True)
        if proyecto:            
            self.actualizar_card(proyecto)
        else:
            self.render_proyectos()

    def abrir_proyecto(self, proyecto):
        self.pack_forget()
        Tareas_View(
            self.parent,
            proyecto=proyecto,
            volver_callback=self.mostrar
        )

    def editar_proyecto(self, proyecto):
        self.pack_forget()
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
            # 🧨 eliminar en API
            eliminar_proyecto(proyecto_id)

            # 🧠 eliminar de lista local
            self.proyectos = [
                p for p in self.proyectos
                if p["Proyecto_ID"] != proyecto_id
            ]

            # 🗑️ eliminar card
            card_data = self.cards.pop(proyecto_id, None)
            if card_data:
                card_data["card"].destroy()

            messagebox.showinfo("Éxito", "Proyecto eliminado correctamente")

            # 🧼 si no quedan proyectos
            if not self.cards:
                self.render_proyectos()

        except Exception as e:
            messagebox.showerror("Error", str(e))