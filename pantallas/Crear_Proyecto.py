from datetime import datetime
import customtkinter as ctk
from tkinter import messagebox
from tkcalendar import DateEntry
from pantallas.api.proyectos_api import crear_proyecto, editar_proyecto


class CrearProyectoView(ctk.CTkFrame):

    def __init__(self, parent, proyectos, callback_volver,proyecto=None):
        super().__init__(parent)
        self.parent = parent
        self.proyectos = proyectos
        self.callback_volver = callback_volver
        self.proyecto = proyecto
        

        self.pack(fill="both", expand=True)        
        
        if self.proyecto:
            self.modo = "EDITAR"
            self.proyecto_id = self.proyecto["Proyecto_ID"]
        else:
            self.modo = "CREAR"
            self.proyecto_id = None

        # ================= CONTENEDOR CENTRAL =================
        center = ctk.CTkFrame(self, fg_color="transparent")
        center.pack(expand=True)

        # ================= TÍTULO =================
        ctk.CTkLabel(
            center,
            text=f"{'Editar Proyecto' if self.modo == 'EDITAR' else '📝 Crear Proyecto'}",
            font=ctk.CTkFont(size=24, weight="bold")
        ).pack(pady=(10, 20))

        # ================= FRAME FORM =================
        form = ctk.CTkFrame(center, width=650, height=340)
        form.pack()
        form.pack_propagate(False)

        # ================= NOMBRE =================
        self.entry_nombre = ctk.CTkEntry(
            form,
            placeholder_text="Nombre del proyecto",
            height=38
        )
        self.entry_nombre.pack(fill="x", padx=20, pady=(25, 12))

        # ================= DESCRIPCIÓN =================
        ctk.CTkLabel(
            form,
            text="Descripción",
            font=("Arial", 12),
            text_color="gray"
        ).pack(anchor="w", padx=20)
        self.txt_descripcion = ctk.CTkTextbox(
            form,
            height=110
        )
        self.txt_descripcion.pack(fill="x", padx=20, pady=(0, 12))

        # ================= ESTADO =================
        self.combo_estado = ctk.CTkComboBox(
            form,
            values=["Pendiente", "En progreso", "Finalizado"],
            height=36
        )
        self.combo_estado.set("Pendiente")
        self.combo_estado.pack(fill="x", padx=20, pady=(0, 18))

        # ================= FECHAS =================
        fechas = ctk.CTkFrame(form, fg_color="transparent")
        fechas.pack(fill="x", padx=20)

        fechas.grid_columnconfigure((0, 1), weight=1)

        ctk.CTkLabel(fechas, text="Inicio").grid(row=0, column=0, sticky="w")
        self.entry_inicio = DateEntry(fechas, font=("Segoe UI", 14))
        self.entry_inicio.grid(row=1, column=0, sticky="w", pady=(4, 0))

        ctk.CTkLabel(fechas, text="Fin").grid(row=0, column=1, sticky="w")
        self.entry_fin = DateEntry(fechas, font=("Segoe UI", 14))
        self.entry_fin.grid(row=1, column=1, sticky="w", pady=(4, 0))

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
            text="Actualizar" if self.modo == "EDITAR" else "Guardar",
            width=160,
            command=self.guardar_editar,
            fg_color="#F87C63",
            hover_color="#F4320B"
        ).pack(side="left", padx=12)

        if self.modo == "EDITAR":
            self.cargar_datos()
        

    # ================= LÓGICA =================

    def cargar_datos(self):
        inicio_date = datetime.strptime(
            self.proyecto["Fecha_Inicio"], "%Y-%m-%d"
        ).date()

        fin_date = datetime.strptime(
            self.proyecto["Fecha_Final"], "%Y-%m-%d"
        ).date()

        self.proyecto_id = self.proyecto["Proyecto_ID"]

        self.entry_nombre.delete(0, "end")
        self.entry_nombre.insert(0, self.proyecto["Nombre_Proyecto"])

        self.txt_descripcion.delete("1.0", "end")
        self.txt_descripcion.insert("1.0", self.proyecto["Descripción"])

        self.entry_inicio.set_date(inicio_date)
        self.entry_fin.set_date(fin_date)

        self.combo_estado.set(self.proyecto["Estado_Proyecto"])

    def guardar_editar(self):
        if not self.entry_nombre.get():
            messagebox.showerror("Error", "El nombre del proyecto es obligatorio")
            return

        payload = {
            "Nombre_Proyecto": self.entry_nombre.get(),
            "Descripción": self.txt_descripcion.get("1.0", "end").strip(),
            "Fecha_Inicio": self.entry_inicio.get_date().strftime("%Y-%m-%d"),
            "Fecha_Final": self.entry_fin.get_date().strftime("%Y-%m-%d"),
            "Estado_Proyecto": self.combo_estado.get()
        }

        try:
            if self.modo == "CREAR":
                proyecto = crear_proyecto(payload)
                messagebox.showinfo("Éxito", "Proyecto creado correctamente")
            else:
                proyecto = editar_proyecto(self.proyecto_id, payload)
                messagebox.showinfo("Éxito", "Proyecto actualizado correctamente")

            self.callback_volver(proyecto)
            self.destroy()

        except Exception as e:
            messagebox.showerror("Error", str(e))


    def cancelar(self):
        self.pack_forget()
        self.callback_volver()

    

    
