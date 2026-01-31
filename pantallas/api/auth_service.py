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
                return {
                    "success": True,
                    "token": response.json()["access_token"]
                }

            return {
                "success": False,
                "message": response.json().get("detail", "Error al iniciar sesión")
            }

        except Exception as e:
            return {
                "success": False,
                "message": str(e)
            }
