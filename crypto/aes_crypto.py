import os

from cryptography.hazmat.primitives.ciphers.aead import AESGCM


def encrypt_file(file_path):
    with open(file_path, "rb") as f:
        plaintext = f.read()

    key = AESGCM.generate_key(bit_length=256)

    nonce = os.urandom(12)

    aes = AESGCM(key)

    ciphertext = aes.encrypt(
        nonce,
        plaintext,
        None
    )

    return key, nonce, ciphertext


def decrypt_file(
    key,
    nonce,
    ciphertext,
    output_path
):
    aes = AESGCM(key)

    plaintext = aes.decrypt(
        nonce,
        ciphertext,
        None
    )

    with open(output_path, "wb") as f:
        f.write(plaintext)


def decrypt_file(
    encrypted_file,
    key,
    nonce,
    output_file
):

    with open(encrypted_file, "rb") as f:
        ciphertext = f.read()

    aes = AESGCM(key)

    plaintext = aes.decrypt(
        nonce,
        ciphertext,
        None
    )

    with open(output_file, "wb") as f:
        f.write(plaintext)

    return output_file
