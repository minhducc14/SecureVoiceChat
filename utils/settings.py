import json
import os

FILE = "settings.json"


def load():

    default = {

        "theme": "Light",

        "font_size": 14,

        "notification": True,

        "auto_play": True,

        "verify_signature": True,

        "delete_temp": False

    }

    if not os.path.exists(FILE):

        return default

    with open(FILE, "r", encoding="utf-8") as f:

        data = json.load(f)

    default.update(data)

    return default


def save(data):

    with open(FILE, "w", encoding="utf-8") as f:

        json.dump(
            data,
            f,
            indent=4
        )
