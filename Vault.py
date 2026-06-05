import os
import base64
import json
import hmac
from cryptography.fernet import Fernet
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.backends import default_backend


class Vault:
    LOGIN_PASSWORD = "master.key"
    PASSWORD_FILE = "data.json"
    

    def __init__(self):
        self.key = None
        self.fernet = None
        self.vault_data = []
        self.salt = None
        self.stored_hash = None
        self.kdf_iterations = 390000
        self.kdf_length = 32
        self.kdf_algorithm = hashes.SHA256()

    def create_login(self, psw):
        self.salt = os.urandom(32)

        kdf = PBKDF2HMAC(
        algorithm=self.kdf_algorithm,
        length = self.kdf_length,
        salt=self.salt,
        iterations=self.kdf_iterations,
        backend=default_backend()
        )
        hashed = kdf.derive(psw.encode())
        with open (self.LOGIN_PASSWORD, 'wb') as file:
            file.write(self.salt + b"::" + hashed)

    def login(self, psw):
        with open (self.LOGIN_PASSWORD, 'rb') as file:
            data = file.read()
        
        self.salt, stored_hash = data.split(b"::")
    
        kdf = PBKDF2HMAC(
        algorithm=self.kdf_algorithm,
        length = self.kdf_length,
        salt=self.salt,
        iterations=self.kdf_iterations,
        backend=default_backend())

        hashed_attempt = kdf.derive(psw.encode())
    
        if hmac.compare_digest(hashed_attempt, stored_hash):
            key = base64.urlsafe_b64encode(hashed_attempt)
            self.fernet = Fernet(key)
            return True
        return False
    
    def master_exist(self):
        return os.path.exists(self.LOGIN_PASSWORD)
    
    def add_entry(self, type, wmname, username, password, address, label):
        entry = {"Type": type,
                 "Site/Machine Name": wmname,
                 "Username": username,
                 "Password": password,
                 "Web Address": address,
                 "Label": label}
        self.vault_data.append(entry)
        self.save_vault()

    def save_vault(self):
        plaintext = json.dumps(self.vault_data).encode()
        encrypted = self.fernet.encrypt(plaintext)


        with open(self.PASSWORD_FILE, 'wb') as file:
            file.write(encrypted)



    def load_vault(self):
        if not os.path.exists(self.PASSWORD_FILE):
            self.vault_data = []
            return
        
        with open(self.PASSWORD_FILE, "rb") as file:
            encrypted = file.read()
        
        plaintext=self.fernet.decrypt(encrypted)
        self.vault_data = json.loads(plaintext)

    def edit_entry(self, index, new_entry):
        self.vault_data[index] = new_entry
        self.save_vault()