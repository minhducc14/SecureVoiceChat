from cryptography.hazmat.primitives.asymmetric import rsa
from cryptography.hazmat.primitives import serialization
from cryptography.hazmat.primitives.asymmetric import padding
from cryptography.hazmat.primitives import hashes
import os


KEY_FOLDER = "keys/users"


def generate_key_pair(username):

    os.makedirs(KEY_FOLDER, exist_ok=True)

    private_key = rsa.generate_private_key(
        public_exponent=65537,
        key_size=2048
    )

    public_key = private_key.public_key()

    private_file = f"{KEY_FOLDER}/{username}_private.pem"
    public_file = f"{KEY_FOLDER}/{username}_public.pem"

    with open(private_file, "wb") as f:

        f.write(
            private_key.private_bytes(
                encoding=serialization.Encoding.PEM,
                format=serialization.PrivateFormat.PKCS8,
                encryption_algorithm=serialization.NoEncryption()
            )
        )

    with open(public_file, "wb") as f:

        f.write(
            public_key.public_bytes(
                encoding=serialization.Encoding.PEM,
                format=serialization.PublicFormat.SubjectPublicKeyInfo
            )
        )

    return private_file, public_file


def load_public_key(path):

    with open(path, "rb") as f:

        return serialization.load_pem_public_key(
            f.read()
        )


def load_private_key(path):

    with open(path, "rb") as f:

        return serialization.load_pem_private_key(
            f.read(),
            password=None
        )


def encrypt_key(aes_key, public_key_path):

    public_key = load_public_key(public_key_path)

    encrypted_key = public_key.encrypt(

        aes_key,

        padding.OAEP(

            mgf=padding.MGF1(
                algorithm=hashes.SHA256()
            ),

            algorithm=hashes.SHA256(),

            label=None
        )
    )

    return encrypted_key


def decrypt_key(encrypted_key, private_key_path):

    private_key = load_private_key(
        private_key_path
    )

    aes_key = private_key.decrypt(

        encrypted_key,

        padding.OAEP(

            mgf=padding.MGF1(
                algorithm=hashes.SHA256()
            ),

            algorithm=hashes.SHA256(),

            label=None
        )
    )

    return aes_key
