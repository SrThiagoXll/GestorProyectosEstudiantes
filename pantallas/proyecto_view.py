from tkinter import messagebox
import customtkinter as ctk
from pantallas.Crear_Proyecto import CrearProyectoView
from pantallas.TareasView import Tareas_View
from pantallas.json.utilidades_json import calcular_resumen_proyecto, guardar_proyectos


class ProyectosView(ctk.CTkFrame):

    def __init__(self, parent, proyectos, show_tareas_callback):
        super().__init__(parent)
        self.parent = parent
        self.proyectos = proyectos       
        self.show_tareas_callback = show_tareas_callback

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

    def color_progreso(porcentaje):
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

        for proyecto in self.proyectos:
            card = ctk.CTkFrame(self.container, cursor="hand2")
            card.pack(fill="x", pady=6)

            resumen = calcular_resumen_proyecto(proyecto)

            # ================= COLOR SEGÚN PROGRESO =================
            porcentaje = resumen["porcentaje"]

            if porcentaje == 0:
                color_barra = "#bdbdbd"    # Pendiente
                color_texto = "#616161"
            elif porcentaje < 100:
                color_barra = "#f9a825"     # En progreso
                color_texto = "#f57f17"
            else:
                color_barra = "#2e7d32"     # Finalizado
                color_texto = "#1b5e20"

            # ================= CLICK EN TODO EL CARD =================
            card.bind(
                "<Button-1>",
                lambda e, p=proyecto: self.show_tareas_callback(p)
            )

            # ================= CONTENIDO =================
            nombre = ctk.CTkLabel(
                card,
                text=proyecto["Nombre_Proyecto"],
                font=ctk.CTkFont(size=14, weight="bold")
            )
            nombre.pack(anchor="w", padx=15, pady=(8, 0))

            descripcion = ctk.CTkLabel(
                card,
                text=proyecto["Descripción"],
                font=ctk.CTkFont(size=12, family="Arial")
            )
            descripcion.pack(anchor="w", padx=15, pady=(0, 8))

            info = ctk.CTkLabel(
                card,
                text=f"{proyecto['Fecha_Inicio']} → {proyecto['Fecha_Final']}",
                text_color="gray"
            )
            info.pack(anchor="w", padx=15, pady=(0, 8))

            ctk.CTkLabel(
                card,
                text=(
                    f"📌 Total: {resumen['total']} | "
                    f"⏳ Pendientes: {resumen['pendientes']} | "
                    f"🔄 En progreso: {resumen['progreso']} | "
                    f"✅ Finalizadas: {resumen['finalizadas']}"
                ),
                text_color="gray",
                font=ctk.CTkFont(size=12)
            ).pack(anchor="w", padx=15)

            # ================= TEXTO PROGRESO =================
            ctk.CTkLabel(
                card,
                text=f"Progreso: {porcentaje}%",
                font=ctk.CTkFont(size=11),
                text_color=color_texto
            ).pack(anchor="w", padx=15, pady=(0, 8))

            # ================= BARRA DE PROGRESO =================
            progress = ctk.CTkProgressBar(
                card,
                height=12,
                progress_color=color_barra,
                fg_color="#e0e0e0"
            )
            valor = porcentaje / 100

            # Truco visual: si está en progreso pero muy bajo
            if 0 < valor < 0.03:
                valor = 0.03
            progress.set(valor)
            progress.pack(fill="x", padx=15, pady=(5, 2))

            # ================= BOTONES =================
            btn_delete = ctk.CTkButton(
                card,
                text="🗑️ Eliminar",
                width=40,
                fg_color="#b02a2a",
                hover_color="#8f1f1f",
                command=lambda p=proyecto: self.eliminar_proyecto(p)
            )
            btn_delete.pack(side="right", padx=10)

            btn_edit = ctk.CTkButton(
                card,
                text="✏️ Editar",
                width=40,
                command=lambda p=proyecto: self.editar_proyecto(p),
                fg_color="#FAA18F",
                hover_color="#F87C63"
            )
            btn_edit.pack(side="right", padx=5)

            # ================= CLICK TAMBIÉN EN LABELS =================
            nombre.bind("<Button-1>", lambda e, p=proyecto: self.show_tareas_callback(p))
            info.bind("<Button-1>", lambda e, p=proyecto: self.show_tareas_callback(p))


    def Abrir_crear_proyecto(self):
        self.pack_forget()
        CrearProyectoView(self.parent, self.proyectos, self.mostrar)

    def mostrar(self):
        self.pack(fill="both", expand=True)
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

        if proyecto.get("total_tareas", 0) > 0:
            messagebox.showwarning(
                "No se puede eliminar",
                "Este proyecto tiene tareas asociadas.\nElimínelas primero."
            )
            return

        confirmar = messagebox.askyesno(
            "Eliminar proyecto",
            f"¿Seguro que deseas eliminar el proyecto:\n\n{proyecto['nombre']}?"
        )

        if confirmar:
            self.proyectos.remove(proyecto)

            # ✅ Guardar en JSON
            guardar_proyectos(self.proyectos)

            # 🔄 Refrescar vista
            self.render_proyectos()

