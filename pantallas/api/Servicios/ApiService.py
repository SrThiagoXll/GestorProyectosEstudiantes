class ApiService:
    token = None

    @classmethod
    def set_token(cls, token):
        cls.token = token

    @classmethod
    def get_headers(cls):
        return {
            "Authorization": f"Bearer {cls.token}"
        }
    
    @classmethod
    def headers_with_content_type(cls):
        headers = cls.get_headers()
        headers["Content-Type"] = "application/json"
        return headers