import requests

from pantallas.api.Servicios.ApiService import ApiService
from pantallas.api.auth_session import AuthSession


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

def crear_proyecto(payload: dict):   
    url = "http://localhost:8000/Proyecto/Crear_Proyecto"
    headers = {
        "Content-Type": "application/json"
    }

    response = requests.post(url, json=payload, headers=headers)

    if response.status_code not in (200, 201):
        raise Exception(f"Error al crear proyecto: {response.text}")

    return response.json()

def editar_proyecto(Proyecto_ID, payload):
    url = f"http://127.0.0.1:8000/Proyecto/Actualizar_Proyecto{Proyecto_ID}"
    try:
        
        headers = {
            **ApiService.headers_with_content_type(),
            **ApiService.get_headers()       
        }
        response = requests.put(
            url,
            json=payload,
            headers=headers,
            timeout=10
        )

        if response.status_code not in (200, 204):
            raise Exception(response.json().get("detail", "Error al editar proyecto"))

        # si tu API devuelve el proyecto actualizado
        return response.json() if response.content else payload

    except requests.RequestException as e:
        raise Exception(f"Error de conexión: {e}")


def eliminar_proyecto(Proyecto_ID):
    url = f"http://localhost:8000/Proyecto/Eliminar_Proyecto/{Proyecto_ID}"

    response = requests.delete(url, headers=ApiService.get_headers())
    response.raise_for_status()
    
    if response.status_code not in (200, 204):
        raise Exception(
            response.json().get("detail", "Error al eliminar proyecto")
        )