from sqlite3 import Date
from pantallas.api.Servicios.ApiService import ApiService
import requests

def crear_tarea(proyecto_id, payload):
    url = f"http://localhost:8000/Proyecto/{proyecto_id}/tarea"    

    response = requests.post(url, json=payload, headers=ApiService.headers_with_content_type())

    if response.status_code not in (200, 201):
        raise Exception(f"Error al crear proyecto: {response.text}")

    return response.json()

def obtener_tareas(Proyecto_ID):
    url = f"http://localhost:8000/Proyecto/Obtener_Tarea/{Proyecto_ID}/tareas"
    
    response = requests.get(url,headers=ApiService.get_headers())
    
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
    
def asignar_tarea(Fecha_Asignacion, Fecha_Vencimiento, Usuario_ID:int, Tarea_ID:int):
    url = f"http://localhost:8000/Asignaciones/Asignar_Tarea"    

    response = requests.post(
        url, json={
            "Fecha_Asignacion": Fecha_Asignacion,
            "Fecha_Vencimiento": Fecha_Vencimiento,
            "Usuario_ID": Usuario_ID,
            "Tarea_ID": Tarea_ID
        }, 
        headers=ApiService.headers_with_content_type()
        )
    
    if response.status_code == 201:
        return response.json()
    else:
        if response.status_code != 200:
            try:
                error = response.json().get("detail", "Error al asignar tarea")
            except Exception:
                error = response.text
        raise Exception(error)
    

def obtener_tareas_usuario(Usuario_ID):
    url = f"http://127.0.0.1:8000/TareaUsuario/Usuarios/{Usuario_ID}/tareas"

    response = requests.get(
        url,
        headers=ApiService.get_headers()
    )

    if response.status_code != 200:
        return []
    
    data = response.json()

    return data


def editar_tarea(Tarea_ID, payload):
    url = f"http://127.0.0.1:8000/Tarea/Actualizar_Tarea/{Tarea_ID}"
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
            raise Exception(response.json().get("detail", "Error al editar la tarea"))

        # si tu API devuelve el proyecto actualizado
        return response.json() if response.content else payload

    except requests.RequestException as e:
        raise Exception(f"Error de conexión: {e}")


def eliminar_tarea(Tarea_ID):
    url = f"http://localhost:8000/Tarea/Eliminar_Tarea/{Tarea_ID}"

    response = requests.delete(url, headers=ApiService.get_headers())
    response.raise_for_status()
    
    if response.status_code not in (200, 204):
        raise Exception(
            response.json().get("detail", "Error al eliminar tarea")
        )        