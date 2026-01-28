import requests

def crear_tarea(proyecto_id, payload):
    url = f"http://localhost:8000/Proyecto/{proyecto_id}/tarea"

    headers = {
        "Content-Type": "application/json"
    }

    response = requests.post(url, json=payload, headers=headers)

    if response.status_code not in (200, 201):
        raise Exception(f"Error al crear proyecto: {response.text}")

    return response.json()

def obtener_tareas(proyecto_id):
    url = f"http://localhost:8000/Proyecto/Obtener_Tarea/{proyecto_id}/tareas"
    
    response = requests.get(url)
    
    if response.status_code == 404:
        return []  # proyecto sin tareas

    if response.status_code != 200:
        raise Exception(
            f"Error al obtener tareas ({response.status_code})"
        )

    if not response.text:
        return []

    data = response.json()

    # 🔥 si el backend devuelve {"tareas": [...]}
    if isinstance(data, dict) and "tareas" in data:
        return data["tareas"]    

    return []
    
    