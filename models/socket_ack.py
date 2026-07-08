from dataclasses import dataclass


@dataclass
class SocketAck:

    filename: str

    receiver_id: int

    status: str = "delivered"
