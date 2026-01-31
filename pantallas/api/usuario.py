import requests

def obtener_usuarios():
    url = "http://localhost:8000/Usuario/Obtener_Usuarios"

    response = requests.get(url)
    response.raise_for_status()
    
    if response.status_code != 200:
        raise Exception(response.text)

    data = response.json()

    return data.get("usuario", [])

def crear_usuario(payload:dict):
    url = "http://localhost:8000/Usuario/Crear_Usuario"

    headers = {        
        "Content-Type": "application/json"
    }

    response = requests.post(url, json=payload, headers=headers)

    if response.status_code not in (200, 201):
        raise Exception(f"Error al crear usuario: {response.text}")

    return response.json()