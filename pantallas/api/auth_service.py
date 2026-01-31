import requests

import requests

class AuthService:

    def login(self, username, password):
        url = "http://localhost:8000/login"

        try:
            response = requests.post(
                url,
                json={
                    "username": username,
                    "password": password
                },
                timeout=5
            )

            if response.status_code == 200:
                data = response.json()
                return {
                    "success": True,
                    "access_token": data["access_token"],
                    "usuario": data["usuario"]
                }

            return {
                "success": False,
                "message": response.json().get(
                    "detail", "Error al iniciar sesión"
                )
            }

        except Exception as e:
            return {
                "success": False,
                "message": str(e)
            }

