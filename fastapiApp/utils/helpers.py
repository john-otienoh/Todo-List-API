from argon2 import PasswordHasher
import argon2.exceptions

ph = PasswordHasher()

async def hash_password(password: str):
    hashed_password = hash_password(password)
    return hashed_password
async def verify_hashed_password(password: str, hashed_password: str):
    try:
        is_password_valid = ph.verify(hashed_password, password)
        return is_password_valid
    except argon2.exceptions.VerifyMismatchError:
        return False
