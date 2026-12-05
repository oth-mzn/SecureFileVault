
from cryptography.hazmat.primitives.ciphers.aead import AESGCM
import os

def generate_key():
    key = AESGCM.generate_key(bit_length=256)

    with open("secret.key", "wb") as key_file:
        key_file.write(key)

    print("Cle de chiffrement generee avec succes !")


if __name__ == "__main__":
    generate_key()
