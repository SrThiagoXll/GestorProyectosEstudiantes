import requests

BASE_URL = "http://127.0.0.1:8000"


def crear_proyecto_con_tarea(data: dict):
    response = requests.post(
        f"{BASE_URL}/Proyecto/Crear_Proyecto_Tareas",
        json=data
    )

    if response.status_code == 201:
        return response.json()
    else:
        raise Exception(response.text)

