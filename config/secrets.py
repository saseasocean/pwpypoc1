from Crypto.Cipher import AES
from Crypto.Util.Padding import pad, unpad
import base64
import os
from dotenv import load_dotenv

load_dotenv()

AES_KEY = os.getenv("AES_KEY").encode('utf-8')
AES_IV = os.getenv("AES_IV").encode('utf-8')

def encrypt_text(plain_text: str) -> str:
    cipher = AES.new(AES_KEY, AES.MODE_CBC, AES_IV)
    ct_bytes = cipher.encrypt(pad(plain_text.encode('utf-8'), AES.block_size))
    ct = base64.b64encode(ct_bytes).decode('utf-8')
    return ct

def decrypt_text(cipher_text: str) -> str:
    cipher = AES.new(AES_KEY, AES.MODE_CBC, AES_IV)
    ct = base64.b64decode(cipher_text)
    pt = unpad(cipher.decrypt(ct), AES.block_size)
    return pt.decode('utf-8')

if __name__ == "__main__":
    users = ["standard_user", "locked_out_user", "problem_user", "performance_glitch_user"]
    password = "secret_sauce"
    for user in users:
        encrypted_user = encrypt_text(user)
        print(f"{user}: {encrypted_user}")
    encrypted_pass = encrypt_text(password)
    print(f"password: {encrypted_pass}")