import jwt

SECRET_KEY = "SUPER_SECRET_KEY_CAMBIALA"
ALGORITHM = "HS256"


def decode_token(token):
    try:
        return jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
    except jwt.ExpiredSignatureError:
        return None