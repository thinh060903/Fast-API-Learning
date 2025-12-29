from pwdlib import PasswordHash

password_hash = PasswordHash.recommended()

class Hash():
    @staticmethod  # Thêm dòng này
    def bcrypt(password: str):
        return password_hash.hash(password)
    
    @staticmethod  # Thêm dòng này
    def verify(hashed_password: str, plain_password: str):
        return password_hash.verify(plain_password, hashed_password)