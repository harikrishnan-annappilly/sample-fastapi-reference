from passlib.context import CryptContext


class PasswordUtil:
    password_context = CryptContext(schemes=["argon2"], deprecated="auto")
    secure_password = True  # Toggle between hashed and plain password

    @classmethod
    def hash_password(cls, password):
        hashed_password = cls.password_context.hash(password) if cls.secure_password else password
        return hashed_password

    @classmethod
    def verify_password(cls, password, hashed_password):
        verify = (
            cls.password_context.verify(secret=password, hash=hashed_password)
            if cls.secure_password
            else password == hashed_password
        )
        return verify
