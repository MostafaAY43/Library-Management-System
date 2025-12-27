# session.py

class Session:

    current_user = None
    user_role = None

    @classmethod
    def login(cls, user_data):
        cls.current_user = user_data
        cls.user_role = user_data.get('Role')

    @classmethod
    def logout(cls):
        cls.current_user = None
        cls.user_role = None

    @classmethod
    def is_logged_in(cls):
        return cls.current_user is not None

    @classmethod
    def is_admin(cls):
        return cls.user_role == 'admin'

    @classmethod
    def is_customer(cls):
        return cls.user_role == 'customer'

    @classmethod
    def get_user_id(cls):
        if cls.current_user:
            return cls.current_user.get('UserID')
        return None

    @classmethod
    def get_username(cls):
        if cls.current_user:
            return cls.current_user.get('Username')
        return None

    @classmethod
    def get_full_name(cls):
        if cls.current_user:
            fname = cls.current_user.get('FName', '')
            lname = cls.current_user.get('LName', '')
            return f"{fname} {lname}".strip()
        return None