import logging


class AudioController:
    def __init__(self):
        # Quản lý trạng thái để giao diện dễ dàng kiểm soát
        self._is_recording = False
        self._is_playing = False
        self.logger = logging.getLogger(__name__)

    @property
    def is_recording(self):
        return self._is_recording

    def record(self):
        """Bắt đầu ghi âm."""
        if self._is_recording:
            self.logger.warning("Đang trong quá trình ghi âm.")
            return False

        try:
            # TODO: Gọi service ghi âm ở đây
            self._is_recording = True
            return True
        except Exception as e:
            self.logger.error(f"Lỗi khi bắt đầu ghi âm: {e}")
            return False

    def stop(self):
        """Dừng mọi tiến trình (Ghi âm hoặc Phát)."""
        if self._is_recording:
            # TODO: Gọi service dừng ghi âm
            self._is_recording = False

        if self._is_playing:
            # TODO: Gọi service dừng phát
            self._is_playing = False

        return True

    def play(self):
        """Phát file âm thanh."""
        if self._is_recording:
            return False, "Không thể phát khi đang ghi âm."

        try:
            # TODO: Gọi service phát âm thanh
            self._is_playing = True
            return True, "Đang phát..."
        except Exception as e:
            return False, str(e)
