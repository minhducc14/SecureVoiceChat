class UserSession:

    current_user = None

    current_user_id = None

    public_key = None

    private_key = None

    logged_in = False

    @classmethod
    def login(
        cls,
        username,
        user_id=None
    ):

        cls.current_user = username

        cls.current_user_id = user_id

        cls.logged_in = True

    @classmethod
    def logout(cls):

        cls.current_user = None

        cls.current_user_id = None

        cls.public_key = None

        cls.private_key = None

        cls.logged_in = False
