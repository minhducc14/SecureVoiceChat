from dataclasses import dataclass


@dataclass
class VoiceMessage:

    sender_id: int

    receiver_id: int

    filename: str

    encrypted_key: bytes

    nonce: bytes

    encrypted_file: str

    signature: bytes

    timestamp: str

    status: str = "sent"
