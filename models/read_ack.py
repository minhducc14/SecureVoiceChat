from dataclasses import dataclass


@dataclass
class ReadAck:

    sender_id: int
    receiver_id: int
