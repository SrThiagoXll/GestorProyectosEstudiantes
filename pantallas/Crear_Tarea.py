from datetime import datetime
import customtkinter as ctk
from tkinter import messagebox
from tkcalendar import DateEntry
from pantallas.api.tarea_api import crear_tarea, editar_tarea

class CrearTareaView(ctk.CTkFrame):

    def __init__(self, parent, proyecto,proyectos, callback_volver,tarea=None):
        super().__init__(parent)
        self.parent = parent
        self.proyecto = proyecto
        self.proyectos = proyectos
        self.callback_volver = callback_volver
        self.tarea = tarea       

        self.pack(fill="both", expand=True)

        if self.tarea:
            self.modo = "EDITAR"
            self.tarea_id = self.tarea["Tarea_ID"]            
        else:
            self.modo = "CREAR"
            self.proyecto_id = self.proyecto["Proyecto_ID"]

        # ================= CONTENEDOR CENTRAL =================
        center = ctk.CTkFrame(self, fg_color="transparent")
        center.pack(expand=True)

        # ================= TÍTULO =================
        ctk.CTkLabel(
            center,
            text='Editar Tarea' if self.modo == 'EDITAR' else"📝 Crear Tarea",
            font=ctk.CTkFont(size=24, weight="bold")
        ).pack(pady=(10, 20))

        # ================= FORM =================
        form = ctk.CTkFrame(center, width=650, height=420)
        form.pack()
        form.pack_propagate(False)

        # ================= NOMBRE =================        
        self.entry_nombre = ctk.CTkEntry(
            form,
            placeholder_text="Nombre de la tarea",
            height=38
        )
        self.entry_nombre.pack(fill="x", padx=20, pady=(4, 12))

        # ================= DESCRIPCIÓN =================
        ctk.CTkLabel(form, text="Descripción").pack(anchor="w", padx=20)
        self.txt_descripcion = ctk.CTkTextbox(
            form,
            height=110
        )
        self.txt_descripcion.pack(fill="x", padx=20, pady=(4, 12))

        # ================= ESTADO & PRIORIDAD =================
        estado_prioridad = ctk.CTkFrame(form, fg_color="transparent")
        estado_prioridad.pack(fill="x", padx=20, pady=(0, 18))

        estado_prioridad.grid_columnconfigure((0, 1), weight=1)

        # ----- Estado -----
        ctk.CTkLabel(estado_prioridad, text="Estado").grid(row=0, column=0, sticky="w")
        self.combo_estado = ctk.CTkComboBox(
            estado_prioridad,
            values=["Pendiente", "En progreso", "Finalizada"],
            height=36
        )
        self.combo_estado.set("Pendiente")
        self.combo_estado.grid(row=1, column=0, sticky="ew", padx=(0, 10), pady=(4, 0))

        # ----- Prioridad -----
        ctk.CTkLabel(estado_prioridad, text="Prioridad").grid(row=0, column=1, sticky="w")
        self.combo_prioridad = ctk.CTkComboBox(
            estado_prioridad,
            values=["Baja", "Media", "Alta"],
            height=36
        )
        self.combo_prioridad.set("Media")
        self.combo_prioridad.grid(row=1, column=1, sticky="ew", padx=(10, 0), pady=(4, 0))


        # ================= FECHAS =================
        fechas = ctk.CTkFrame(form, fg_color="transparent")
        fechas.pack(fill="x", padx=20)

        fechas.grid_columnconfigure((0, 1), weight=1)

        ctk.CTkLabel(fechas, text="Fecha inicio").grid(row=0, column=0, sticky="w")
        self.entry_inicio = DateEntry(fechas, font=("Segoe UI", 14))
        self.entry_inicio.grid(row=1, column=0, sticky="w", pady=(4, 0))

        ctk.CTkLabel(fechas, text="Fecha final").grid(row=0, column=1, sticky="w")
        self.entry_fin = DateEntry(fechas, font=("Segoe UI", 14))
        self.entry_fin.grid(row=1, column=1, sticky="w", pady=(4, 0))

        # ================= BOTONES =================
        botones = ctk.CTkFrame(center, fg_color="transparent")
        botones.pack(pady=25)

        ctk.CTkButton(
            botones,
            text="Cancelar",
            width=160,            
            command=self.cancelar,
            fg_color="#701705",
            hover_color="#F87C63"
        ).pack(side="left", padx=12)

        ctk.CTkButton(
            botones,
            text="Actualizar" if self.modo == "EDITAR" else"Guardar",
            width=160,
            command=self.guardar,
            fg_color="#F87C63",
            hover_color="#F4320B"
        ).pack(side="left", padx=12)

        if self.tarea:
            self.cargar_datos()

    # ================= LÓGICA =================

    def cargar_datos(self):
        inicio_date = datetime.strptime(
            self.tarea["Fecha_Inicio"], "%Y-%m-%d"
        ).date()

        fin_date = datetime.strptime(
            self.tarea["Fecha_Final"], "%Y-%m-%d"
        ).date()

        self.tarea_id = self.tarea["Tarea_ID"]

        self.entry_nombre.delete(0, "end")
        self.entry_nombre.insert(0, self.tarea["Nombre_Tarea"])

        self.txt_descripcion.delete("1.0", "end")
        self.txt_descripcion.insert("1.0", self.tarea["Descripción"])

        self.entry_inicio.set_date(inicio_date)
        self.entry_fin.set_date(fin_date)

        self.combo_estado.set(self.tarea["Estado_Tarea"])
        self.combo_prioridad.set(self.tarea["Prioridad"])

    def guardar(self):

        if not self.entry_nombre.get():
            messagebox.showerror("Error", "El nombre de la tarea es obligatorio")
            return

        inicio = self.entry_inicio.get_date()
        fin = self.entry_fin.get_date()

        if fin < inicio:
            messagebox.showerror(
                "Error de fechas",
                "La fecha final no puede ser anterior a la fecha de inicio"
            )
            return

        tarea_data = {
            "Nombre_Tarea": self.entry_nombre.get(),
            "Descripción": self.txt_descripcion.get("1.0", "end").strip(),
            "Fecha_Inicio": inicio.strftime("%Y-%m-%d"),
            "Fecha_Final": fin.strftime("%Y-%m-%d"),
            "Estado_Tarea": self.combo_estado.get(),
            "Prioridad": self.combo_prioridad.get()
        }

        try:
            # 🔵 EDITAR
            if self.tarea:
                payload = {
                    **tarea_data,
                    "Proyecto_ID": self.proyecto["Proyecto_ID"]
                }

                editar_tarea(self.tarea_id, payload)

                messagebox.showinfo("Éxito", "Tarea actualizada correctamente")

            # 🟢 CREAR
            else:
                if "tareas" not in self.proyecto:
                    self.proyecto["tareas"] = []

                payload = {
                    **tarea_data,
                    "Proyecto_ID": self.proyecto["Proyecto_ID"]
                }

                tarea_creada = crear_tarea(self.proyecto["Proyecto_ID"], payload)

                # opcional: agregar a lista local
                self.proyecto["tareas"].append(tarea_creada or tarea_data)

                messagebox.showinfo("Éxito", "Tarea creada correctamente")

            self.pack_forget()
            self.callback_volver()

        except Exception as e:
            messagebox.showerror("Error", str(e))


    def cancelar(self):
        self.pack_forget()
        self.callback_volver()
