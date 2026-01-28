import json
import os

RUTA = "pantallas/datos/proyectos.json"

def cargar_proyectos():
    if not os.path.exists(RUTA):
        return []

    with open(RUTA, "r", encoding="utf-8") as f:
        return json.load(f)

def guardar_proyectos(proyectos):
    os.makedirs("data", exist_ok=True)

    with open(RUTA, "w", encoding="utf-8") as f:
        json.dump(proyectos, f, indent=4, ensure_ascii=False)

def calcular_resumen_proyecto(proyecto):
    tareas = proyecto.get("tareas", [])

    total = len(tareas)
    pendientes = 0
    progreso = 0
    finalizadas = 0
    progreso_real = 0

    for t in tareas:
        estado = t["Estado_Tarea"]

        if estado == "Pendiente":
            pendientes += 1
            progreso_real += 0
        elif estado == "En progreso":
            progreso += 1
            progreso_real += 0.5
        elif estado == "Finalizada":
            finalizadas += 1
            progreso_real += 1

    porcentaje = int((progreso_real / total) * 100) if total > 0 else 0

    return {
        "total": total,
        "pendientes": pendientes,
        "progreso": progreso,
        "finalizadas": finalizadas,
        "porcentaje": porcentaje
    }
