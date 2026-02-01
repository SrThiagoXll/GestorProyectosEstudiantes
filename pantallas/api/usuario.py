import requests

from pantallas.api.Servicios.ApiService import ApiService

def obtener_usuarios(token):
    url = "http://localhost:8000/Usuario/Obtener_Usuarios"

    headers = {
        "Authorization": f"Bearer {token}"
    }

    response = requests.get(url, headers=headers)
    response.raise_for_status()
    
    if response.status_code != 200:
        raise Exception(response.text)

    data = response.json()

    return data.get("usuarios", [])

def obtener_usuario_por_id(usuario_id, token):
    url = f"http://localhost:8000/Usuario/Obtener_Usuario/{usuario_id}"    

    response = requests.get(url, headers=ApiService.get_headers())

    if response.status_code == 200:
        return response.json()
    else:
        return None

def crear_usuario(payload:dict):
    url = "http://localhost:8000/Usuario/Crear_Usuario"    

    response = requests.post(url, json=payload, headers=ApiService.headers_with_content_type())

    if response.status_code not in (200, 201):
        raise Exception(f"Error al crear usuario: {response.text}")

    return response.json()