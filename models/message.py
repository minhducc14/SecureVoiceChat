from dataclasses import dataclass


@dataclass
class VoiceMessage:

    voice_id: str
    sender_id: int
    receiver_id: int

    file_name: str
    duration: float
    file_format: str

    timestamp: str
    nonce: str
    signature: str

    status: str
