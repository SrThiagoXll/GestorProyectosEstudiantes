import requests

def crear_tarea(proyecto_id, payload):
    url = f"http://localhost:8000/Proyecto/{proyecto_id}/tareas"

    headers = {
        # "Authorization": f"Bearer {token}",
        "Content-Type": "application/json"
    }

    response = requests.post(url, json=payload, headers=headers)

    if response.status_code == 201:
        return response.json()
    else:
        raise Exception(response.json().get("detail", "Error al crear tarea"))

def obtener_tareas(proyecto_id):
    url = f"http://localhost:8000/Proyecto/Obtener_Tarea/{proyecto_id}"

    response = requests.get(url)

    if response.status_code != 200:
        raise Exception(f"Error al obtener tareas: {response.text}")

    data = response.json()

    # 🔥 Ajusta según lo que devuelva tu API
    # Ejemplo esperado:
    # { "tareas": [ {...}, {...} ] }
    return data.get("tareas", [])