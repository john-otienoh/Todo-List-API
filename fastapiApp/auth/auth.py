import jwt
import time
from config.config import settings
from schema.schema import SignUser

JWT_SECRET = settings.JWT_SECRET
JWT_ALGORITHM = settings.JWT_ALGORITHM
expiration_time = time.time() + (2*60*60)

def sign_jwt(user: SignUser):
    payload = {
        "user_id": user.username,
        "user_email": user.email,
        "role": user.role,
        "expires": expiration_time
    }
    token = jwt.encode(payload, JWT_SECRET, JWT_ALGORITHM)
    return token_responce(token=token)

def decode_jwt(token: str):
    try:
        decoded_token = jwt.decode(
            token, JWT_SECRET, algorithms=[JWT_ALGORITHM]
        )
        return decoded_token if decoded_token['expires'] >= time.time() else {}
    except:
        return {}
    
def token_responce(token: str):
    return{
        "access_token": token
    }
