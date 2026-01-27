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

def obtener_proyectos():
    url = "http://localhost:8000/Proyecto/Obtener_Proyectos"

    response = requests.get(url)
    response.raise_for_status()
    
    if response.status_code != 200:
        raise Exception(response.text)

    data = response.json()

    return data.get("proyecto", [])