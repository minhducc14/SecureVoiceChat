from dataclasses import dataclass


@dataclass
class User:

    id: int | None
    username: str
    password_hash: str | None = None
    public_key: str | None = None
