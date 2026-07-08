import os
from datetime import datetime

import sounddevice as sd
import soundfile as sf


class AudioService:

    SAMPLE_RATE = 44100
    CHANNELS = 1

    @staticmethod
    def record(seconds=5):

        if not os.path.exists("audio"):
            os.makedirs("audio")

        filename = datetime.now().strftime("%Y%m%d_%H%M%S.wav")

        path = os.path.join(
            "audio",
            filename
        )

        print("Recording...")

        recording = sd.rec(
            int(seconds * AudioService.SAMPLE_RATE),
            samplerate=AudioService.SAMPLE_RATE,
            channels=AudioService.CHANNELS,
            dtype="int16"
        )

        sd.wait()

        sf.write(
            path,
            recording,
            AudioService.SAMPLE_RATE
        )

        print("Saved:", path)

        return path


if __name__ == "__main__":

    AudioService.record(5)
