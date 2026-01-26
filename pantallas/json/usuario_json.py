import json
import os


RUTA_USUARIOS = "pantallas/datos/usuarios.json"

def cargar_usuarios():
    if not os.path.exists(RUTA_USUARIOS):
        return []

    with open(RUTA_USUARIOS, "r", encoding="utf-8") as f:
        return json.load(f)
    
def guardar_usuarios(usuarios):
    os.makedirs("data", exist_ok=True)

    with open(RUTA_USUARIOS, "w", encoding="utf-8") as f:
        json.dump(usuarios, f, indent=4, ensure_ascii=False)


def validar_login(usuario, password):
    usuarios = cargar_usuarios()

    for u in usuarios:
        if u["Nombre_Usuario"] == usuario and u["Contraseña"] == password:
            return u  # usuario válido

    return None