from dataclasses import dataclass


@dataclass
class OnlineStatus:

    user_id: int

    online: bool
