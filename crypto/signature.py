import json

from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.asymmetric import padding
from cryptography.hazmat.primitives import serialization


def load_private_key(path):

    with open(path, "rb") as f:
        return serialization.load_pem_private_key(
            f.read(),
            password=None
        )


def load_public_key(path):

    with open(path, "rb") as f:
        return serialization.load_pem_public_key(
            f.read()
        )


def sign_metadata(metadata, private_key_path):

    private_key = load_private_key(
        private_key_path
    )

    metadata_bytes = json.dumps(
        metadata,
        sort_keys=True
    ).encode()

    signature = private_key.sign(
        metadata_bytes,
        padding.PSS(
            mgf=padding.MGF1(
                hashes.SHA256()
            ),
            salt_length=padding.PSS.MAX_LENGTH
        ),
        hashes.SHA256()
    )

    return signature


def verify_metadata(
        metadata,
        signature,
        public_key_path
):

    public_key = load_public_key(
        public_key_path
    )

    metadata_bytes = json.dumps(
        metadata,
        sort_keys=True
    ).encode()

    try:

        public_key.verify(
            signature,
            metadata_bytes,
            padding.PSS(
                mgf=padding.MGF1(
                    hashes.SHA256()
                ),
                salt_length=padding.PSS.MAX_LENGTH
            ),
            hashes.SHA256()
        )

        return True

    except Exception:
        return False


def sign_data(data, private_key_path):

    private_key = load_private_key(private_key_path)

    return private_key.sign(

        data,

        padding.PSS(

            mgf=padding.MGF1(
                hashes.SHA256()
            ),

            salt_length=padding.PSS.MAX_LENGTH
        ),

        hashes.SHA256()
    )


def verify_data(
        data,
        signature,
        public_key_path
):

    public_key = load_public_key(public_key_path)

    try:

        public_key.verify(

            signature,

            data,

            padding.PSS(

                mgf=padding.MGF1(
                    hashes.SHA256()
                ),

                salt_length=padding.PSS.MAX_LENGTH
            ),

            hashes.SHA256()
        )

        return True

    except Exception:

        return False
