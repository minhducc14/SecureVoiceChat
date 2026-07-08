class NavigationManager:

    def __init__(self, app):

        self.app = app
        self.current_frame = None

    def show(self, frame_class):

        if self.current_frame:
            self.current_frame.destroy()

        self.current_frame = frame_class(self.app)

        self.current_frame.pack(
            fill="both",
            expand=True
        )

        self.current_frame.focus_set()
