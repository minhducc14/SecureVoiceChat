from dataclasses import dataclass


@dataclass
class DeleteMessage:

    message_id: int

    sender_id: int

    receiver_id: int
