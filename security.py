from passlib.context import CryptContext

# Create a passwrod hashing context using the bcrypt algorithm 
pwd_context = CryptContext(schemes=["bcrypt"], deprecated = "auto")

def hash_password(password: str) -> str:
    return pwd_context.hash(password)