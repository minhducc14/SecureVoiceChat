from crypto.aes_crypto import (
    encrypt_file,
    decrypt_file
)

from crypto.rsa_crypto import (
    encrypt_key,
    decrypt_key
)

from crypto.signature import (
    sign_data,
    verify_data
)


class CryptoService:

    @staticmethod
    def encrypt_audio(file_path):
        key, nonce, ciphertext = encrypt_file(file_path)
        return {
            "key": key,
            "nonce": nonce,
            "ciphertext": ciphertext
        }

    @staticmethod
    def protect_message(
        sender_private_key,
        receiver_public_key,
        filename
    ):
        data = CryptoService.encrypt_audio(filename)

        encrypted_key = encrypt_key(
            data["key"],
            receiver_public_key
        )

        signature = sign_data(
            data["ciphertext"],
            sender_private_key
        )

        return {
            "nonce": data["nonce"],
            "ciphertext": data["ciphertext"],
            "encrypted_key": encrypted_key,
            "signature": signature
        }

    @staticmethod
    def decrypt_audio(
        encrypted_file,
        encrypted_key,
        nonce,
        receiver_private_key,
        output_file
    ):

        aes_key = decrypt_key(
            encrypted_key,
            receiver_private_key
        )

        decrypt_file(
            encrypted_file,
            aes_key,
            nonce,
            output_file
        )

        return output_file

    @staticmethod
    def verify_signature(
        ciphertext,
        signature,
        sender_public_key
    ):

        return verify_data(

            ciphertext,

            signature,

            sender_public_key

        )
