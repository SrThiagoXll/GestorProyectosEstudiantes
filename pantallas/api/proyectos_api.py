import requests

from pantallas.api.auth_session import AuthSession




def crear_proyecto(payload: dict):   
    url = "http://localhost:8000/Proyecto/Crear_Proyecto"
    headers = {
        "Content-Type": "application/json"
    }

    response = requests.post(url, json=payload, headers=headers)

    if response.status_code not in (200, 201):
        raise Exception(f"Error al crear proyecto: {response.text}")

    return response.json()

def obtener_proyectos():
    url = "http://localhost:8000/Proyecto/Obtener_Proyectos"

    headers = {
        "Authorization": f"Bearer {AuthSession.token}"
    }

    response = requests.get(url, headers=headers)
    response.raise_for_status()
    
    if response.status_code != 200:
        raise Exception(response.text)

    data = response.json()

    return data.get("proyecto", [])

    


