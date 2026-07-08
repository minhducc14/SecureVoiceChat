import os
import uuid
from tkinter import filedialog
import winsound


class FileService:

    @staticmethod
    def choose_audio():

        file_path = filedialog.askopenfilename(

            title="Choose Voice File",

            filetypes=[
                ("Wave Audio", "*.wav")
            ]

        )

        return file_path

    @staticmethod
    def save_cipher(ciphertext):

        folder = "audio/encrypted"

        os.makedirs(
            folder,
            exist_ok=True
        )

        filename = f"{uuid.uuid4().hex}.enc"

        path = os.path.join(
            folder,
            filename
        )

        with open(path, "wb") as f:
            f.write(ciphertext)

        return path

    @staticmethod
    def play_audio(path):

        if os.path.exists(path):
            winsound.PlaySound(
                path,
                winsound.SND_FILENAME
            )
